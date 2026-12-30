# Counterexamples over a four-letter alphabet to a conjecture on palindromic subsequences

**Not peer reviewed.** The proofs, the program, the figure and the text were made by AI systems; see "Use of AI" below.

## Introduction

A *word* is a nonempty finite sequence of letters. A *subsequence* of a word $w$ is a word obtained from $w$ by deleting some letters (possibly none) and keeping the order of the others. A *palindrome* is a word that reads the same forwards and backwards. A *palindromic subsequence* of $w$ is a subsequence of $w$ that is a palindrome, and $L(w)$ denotes the maximum length of such a subsequence. For example, the longest palindromic subsequences of $w=01203$ are $010$ and $020$, so $L(w)=3$.

Müllner and Ryzhikov pose the following conjecture on words without equal adjacent letters [1, Conjecture 17], stated here in our notation.

> Let $k\ge2$, and let $w$ be a word of length $n$ over an alphabet of $k$ letters. If no two adjacent letters of $w$ are equal, then $L(w)\ge\dfrac{n-1}{k-1}$.

For $k=2$ the two letters alternate in $w$. If $n$ is odd, then $w$ is a palindrome, and if $n$ is even, it becomes one when the last letter is deleted. So the conjecture holds in this case. The case $k=3$ is proved in [1, Proposition 16]. The authors report that they checked the conjecture by computer up to $n=21$ for $k=4$ and up to $n=18$ for $k=5$. There are words for which equality holds; for example, if $w$ contains each of the $k$ letters exactly once, then $n=k$ and $L(w)=1$. The authors also describe the conjectured lower bound as tight up to a small additive constant; that is, it could be raised by at most a small constant.

For two letters $x,y$ and a positive integer $s$, let $(xy)^s$ be the word of length $2s$ obtained by writing $xy$ exactly $s$ times. For every positive integer $t$ we define a word $W_t$ over the four letters $0,1,2,3$ as follows. It is the concatenation of 14 words from left to right; the three lines form a single word.

$$
\begin{aligned}
W_t=\ &(01)^{11t}(03)^{t}(01)^{2t}(03)^{2t}(02)^{2t}\\
&(12)^{4t}(13)^{t}(02)^{t}(12)^{4t}\\
&(13)^{2t}(03)^{2t}(23)^{2t}(03)^{t}(23)^{11t}.
\end{aligned}
$$

**Theorem.** The word $W_t$ has length $92t$, and no two adjacent letters of $W_t$ are equal. Moreover, $L(W_t)\le30t+13$.

**Corollary.** For every $t\ge21$, the word $W_t$ is a counterexample to the conjecture for $k=4$.

*Proof.* Let $n=92t$. By the theorem, $3L(W_t)\le90t+39$. If $t\ge21$, then $90t+39<92t-1=n-1$, so $L(W_t)<(n-1)/3$. ∎

For example, $W_{21}$ has length $n=1932$. The conjecture would give $L(W_{21})\ge1931/3$, hence $L(W_{21})\ge644$, whereas the theorem gives $L(W_{21})\le643$.

For $k=4$, the conjecture does not become true if a constant is subtracted from the right-hand side. By the theorem, $L(W_t)\le\frac{15}{46}n+13$, and $\frac{15}{46}=0.326\ldots$ is less than $\frac13$. So for every constant $d$ we have $L(W_t)<\frac n3-d$ for all sufficiently large $t$.

The table shows the exact value of $L(W_t)$, found by computer, for three values of $t$.

| $t$ | length $n$ | $L(W_t)$ | $(n-1)/3$ | conjectured bound |
|---:|---:|---:|---:|---|
| 8 | 736 | 245 | 245 | holds (equality) |
| 9 | 828 | 275 | 275.666… | fails |
| 21 | 1932 | 635 | 643.666… | fails |

For every $t$ from 1 to 30, the computation gave $L(W_t)=30t+5$. Together with the corollary, this shows that $W_t$ is a counterexample if $t\ge9$ and is not one if $t\le8$ (for $t\le20$, this rests on the computation alone). The shortest of these counterexamples is $W_9$, which has length 828.

There are shorter counterexamples that are not of the form $W_t$. Let $V$ be the following word, obtained from $W_6$ by inserting one letter at each of five places. The inserted letters are underlined.

$$
\begin{aligned}
V=\ &\underline{1}\,(01)^{66}(03)^{6}(01)^{12}\,\underline{3}\,(03)^{12}(02)^{12}\\
&(12)^{24}(13)^{6}\,\underline{1}\,(02)^{6}(12)^{24}\\
&\underline{3}\,(13)^{12}(03)^{12}(23)^{12}(03)^{6}(23)^{66}\,\underline{2}.
\end{aligned}
$$

The word $V$ uses four letters and has length 557, and no two adjacent letters of $V$ are equal. The computation gives $L(V)=185$, which is less than the conjectured bound $(557-1)/3=185.333\ldots$. So $V$ is also a counterexample to the conjecture for $k=4$. We have not examined in detail whether there are shorter ones.

The conjecture is a statement about all $k\ge2$, so a counterexample with $k=4$ disproves it. For each $k\ge5$, our result leaves open whether the conjectured bound holds.

## Construction and proof

The formula for $W_t$ is a product of 14 factors of the form $(xy)^s$. We call them, from left to right, *block* 1 to *block* 14. Let $A_i$ be the set of the two letters that occur in block $i$, and write the exponent of block $i$ as $a_it$. If the set $\{x,y\}$ is abbreviated to $xy$, then

- $A_1,\ldots,A_{14}$ are 01, 03, 01, 03, 02, 12, 13, 02, 12, 13, 03, 23, 03, 23,
- $a_1,\ldots,a_{14}$ are 11, 1, 2, 2, 2, 4, 1, 1, 4, 2, 2, 2, 1, 11.

**Length and adjacent letters.** Since $a_1+\cdots+a_{14}=46$ and block $i$ has length $2a_it$, the word $W_t$ has length $92t$. Inside a block, two different letters alternate. At the 13 places where two blocks meet, the last letter of one block and the first letter of the next, written as last|first, are, from left to right, 1|0, 3|0, 1|0, 3|0, 2|1, 2|1, 3|0, 2|1, 2|1, 3|0, 3|2, 3|0, 3|2. In each case the two letters are different. So no two adjacent letters of $W_t$ are equal.

It remains to prove $L(W_t)\le30t+13$. We first do a computation with a short sequence of length 46. Then we use the result to prove the inequality for $W_t$.

### A computation with a sequence of length 46

Let $E=(e_1,\ldots,e_{46})$ be the sequence that consists of $a_1$ copies of $A_1$, followed by $a_2$ copies of $A_2$, and so on, up to $a_{14}$ copies of $A_{14}$. Each term of $E$ is a set of two letters. Let $E'=(e'_1,\ldots,e'_{46})$ be the reverse of $E$, so that $e'_q=e_{47-q}$. From left to right, $E'$ consists of $a_{14}$ copies of $A_{14}$, then $a_{13}$ copies of $A_{13}$, and so on, and finally $a_1$ copies of $A_1$.

**Lemma 1.** Let $r\ge0$ be an integer. For all $1\le p_1<\cdots<p_r\le46$ and $1\le q_1<\cdots<q_r\le46$,

$$
|e_{p_1}\cap e'_{q_1}|+\cdots+|e_{p_r}\cap e'_{q_r}|\le30.
$$

Here $|e\cap e'|$ is the number of letters that belong to both $e$ and $e'$, and the left-hand side is 0 if $r=0$.

*Proof.* We regard $e_{p_h}$ and $e'_{q_h}$ as a pair. Let $F(p,q)$ be the maximum of the left-hand side when the pairs are formed only from the first $p$ terms of $E$ and the first $q$ terms of $E'$, and the number $r$ of pairs may also vary. Then $F(p,0)=F(0,q)=0$. Since $p_1<\cdots<p_r$, if $e_p$ is used, it belongs to the last pair, and the same is true of $e'_q$. So if both are used, they form a pair with each other. Hence either $e_p$ and $e'_q$ form a pair, or at least one of them is not used, and $F(p,q)$ is the maximum of the following three numbers.

- $F(p-1,q)$
- $F(p,q-1)$
- $F(p-1,q-1)+|e_p\cap e'_q|$

Filling in the $46\times46$ table with this rule gives $F(46,46)=30$. The following program does the computation. ∎

```python
u = "01 03 01 03 02 12 13 02 12 13 03 23 03 23".split()
a = [11, 1, 2, 2, 2, 4, 1, 1, 4, 2, 2, 2, 1, 11]
E = [set(x) for x, m in zip(u, a) for _ in range(m)]
row = [0] * 47
for x in E:
    new = [0]
    for q, y in enumerate(reversed(E), 1):
        new.append(max(new[-1], row[q],
                       row[q-1] + len(x & y)))
    row = new
print(len(E), row[-1])   # 46 30
```

This table is the only part of the proof that uses a computer.

### Common subsequences of the word and its reverse

Let $W=W_t$, let $W'$ be the reverse of $W$, and let $M=2t$. Block $i$ of $W$ has length $Ma_i$. The word $W'$ also consists of 14 blocks. The $j$-th block of $W'$ from the left is the reverse of block $15-j$ of $W$, so its set of letters is $A_{15-j}$ and its length is $Ma_{15-j}$. We call it block $j$ of $W'$. Two letters alternate inside each block of $W'$, too.

**Lemma 2.** A word that is a subsequence of both $W$ and $W'$ (a *common subsequence*) has length at most $15M+13$.

*Proof.* Take a common subsequence and let $\ell$ be its length. In $W$ and in $W'$, fix the positions from which its letters are taken. Write $W$ above $W'$. For each letter of the common subsequence, draw a line from its position in $W$ to its position in $W'$. This gives $\ell$ lines. Each line joins two equal letters. Since the positions go from left to right both in $W$ and in $W'$, no two lines cross, and no two lines share an endpoint.

![W above and W′ below, with lines joining the equal letters of a common subsequence](lines.svg)

The figure shows a common subsequence of length 35 for $t=1$. The boxes are the blocks, labelled with their two letters. The lines change colour whenever a new bundle, as defined in (1) below, begins.

**(1) Bundles of lines.** Label a line with the pair $(i,j)$ if it joins block $i$ of $W$ to block $j$ of $W'$. From left to right, neither $i$ nor $j$ ever decreases. So the lines with the same label are consecutive; together we call them a *bundle*. From each bundle to the next, $i+j$ increases by at least 1. Since $2\le i+j\le28$, there are at most 27 bundles.

**(2) The number of lines in a bundle.** Let $C$ be a bundle with label $(i,j)$, and let $c_C$ be the number of letters that belong to both $A_i$ and $A_{15-j}$. The *width* of $C$ in $W$ is the number of letters of $W$ from the leftmost to the rightmost line of $C$, both ends included. The width of $C$ in $W'$ is defined in the same way. Let $b_C$ be the smaller of the two widths. If $C$ has $\ell_C$ lines, then

$$
2\ell_C\le c_Cb_C+1.
$$

To see this, note that $c_C$ is 1 or 2, because lines join equal letters. Consider the one of the words $W$ and $W'$ in which the width of $C$ is $b_C$. There the ends of the lines of $C$ lie among $b_C$ consecutive letters. Since every line of $C$ joins block $i$ of $W$ to block $j$ of $W'$, these $b_C$ letters all lie in a single block. If $c_C=2$, the inequality follows from $\ell_C\le b_C$. If $c_C=1$, all lines of $C$ join copies of the same letter. Inside a block this letter occurs only at every second position, so $\ell_C\le(b_C+1)/2$.

There are at most 27 bundles, so summing over all bundles gives

$$
2\ell\le\sum_Cc_Cb_C+27.
$$

It remains to show that $\sum_Cc_Cb_C\le30M$.

**(3) Marks.** Take $b_C$ *marks* for each bundle $C$. Arrange all marks in a row, with the marks of the leftmost bundle first, then those of the next bundle, and so on, and number them $1,2,3,\ldots$ from left to right.

If a bundle has label $(i,j)$, we say that it belongs to block $i$ of $W$ and to block $j$ of $W'$. The bundles that belong to block $i$ of $W$ are consecutive, so their marks have consecutive numbers. The parts of $W$ covered by these bundles lie in block $i$ and do not overlap, and $b_C$ is at most the width of $C$ in $W$. So these bundles have at most $Ma_i$ marks in total.

In the same way, the marks of the bundles that belong to block $j$ of $W'$ have consecutive numbers, and there are at most $Ma_{15-j}$ of them.

**(4) Remainders modulo $M$.** Fix a remainder, and select only the marks whose numbers leave this remainder on division by $M$, in increasing order. By (3), the numbers of the marks of the bundles that belong to block $i$ of $W$ lie among $Ma_i$ consecutive numbers, and exactly $a_i$ of these leave the chosen remainder. So at most $a_i$ of the selected marks come from bundles that belong to block $i$ of $W$. Assign these marks one by one, from left to right, to the $a_i$ terms of $E$ that come from block $i$ (all equal to $A_i$), starting with the leftmost term. In the same way, assign the selected marks from bundles that belong to block $j$ of $W'$ to the $a_{15-j}$ copies of $A_{15-j}$ that form the $j$-th group of $E'$ from the left.

Suppose that the $h$-th selected mark is assigned to the $p_h$-th term of $E$ and to the $q_h$-th term of $E'$. In the order of the marks, neither $i$ nor $j$ in the labels $(i,j)$ of their bundles ever decreases, and the terms that come from the same block are used from left to right. Hence $p_1<p_2<\cdots$ and $q_1<q_2<\cdots$. If the $h$-th selected mark comes from the bundle $C$ with label $(i,j)$, then $|e_{p_h}\cap e'_{q_h}|$ is equal to $|A_i\cap A_{15-j}|=c_C$. So by Lemma 1, the sum of $c_C$ over the selected marks is at most 30.

There are $M$ possible remainders, and every mark is selected for exactly one of them. Since the bundle $C$ has $b_C$ marks, summing over all remainders gives $\sum_Cc_Cb_C\le30M$.

Combining this with (2), we get $2\ell\le30M+27$. Since $\ell$ is an integer, $\ell\le15M+13$. ∎

*Proof of the theorem.* Let $P$ be a palindromic subsequence of $W_t$. Since $P$ does not change when it is reversed, it is also a subsequence of $W'$. By Lemma 2, its length is at most $15M+13=30t+13$. ∎

## Verification by computer

- [check_palindrome.py](check_palindrome.py) (Python standard library only) first checks that the maximum in Lemma 1 is 30. Then, for each $W_t$ with $1\le t\le30$ and for $V$, it checks the length, the set of letters and the adjacent letters, and computes the length of a longest palindromic subsequence in two ways. The first computes $L$ for every contiguous part of the word, obtaining each value from the values for shorter parts. The second computes the length of a longest common subsequence of the word and its reverse, which is known to be equal to the length of a longest palindromic subsequence [1]. The two values agreed for every word. The program uses only integers to compute the lengths and to decide whether the conjectured bound holds. It rounds $(n-1)/3$ to two decimal places for display only.
- [word_557.txt](word_557.txt), [word_828.txt](word_828.txt) and [word_1932.txt](word_1932.txt) contain the words $V$, $W_9$ and $W_{21}$, respectively, written out in full, for use with other programs. The program above also checks that these files agree with the formulas given here.

Put the program and the three word files in the same folder, and run the program as follows. It takes a few seconds.

```
python check_palindrome.py
```

It was tested with Python 3.11.9. The comments and messages of the program are in Japanese. If all checks pass, the last line of the output is すべて確かめた (“everything checked”); if a check fails, the program stops with an error. The program and the data are released under the MIT License, and the text and the figure under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The program checks the equality $L(W_t)=30t+5$ only for $t\le30$; this page does not prove it for larger $t$. For $t\le20$, whether $W_t$ is a counterexample rests on this computation alone, and so does the claim that $V$ is a counterexample. For all $t\ge21$, the proof above shows that $W_t$ is a counterexample. The program does not check the proof of Lemma 2 itself.

## Related work

Bezabeh [2] has checked by computer that the conjecture above (Conjecture 17 of [1]) holds up to $n=40$ for $k=4$ and up to $n=37$ for $k=5$, and has published the results. The counterexamples above all have length at least 557, so they do not contradict this.

For some of the other conjectures stated in [1], counterexamples have already been published. Three of these conjectures concern circular words (words written around a circle, so that the first letter follows the last): Conjectures 1 and 4 were disproved by Csóka, Blázsik, Király and Lenger [3], and Conjecture 7 by Petr and Soukup [4]. For Conjecture 15, on words over two letters without three consecutive equal letters, Hughes [5] gave a counterexample of length 36, and [2] checked by computer that Conjecture 15 has no shorter counterexample. Conjectures 1, 4, 7 and 15 are different from Conjecture 17, and the counterexamples to them are not counterexamples to Conjecture 17. Note that [2] and [5] were produced with the help of AI and have not been peer reviewed.

On 30 December 2026 we looked at the works that cite [1] (as listed by OpenAlex, Semantic Scholar and zbMATH) and searched arXiv, Zenodo, GitHub, MathOverflow and websites that collect mathematical results obtained with AI (Math Discoveries, MathNotSlop and others). We found neither a published proof of Conjecture 17 nor a published counterexample to it. We could not open Google Scholar, and we searched neither the program code on GitHub nor social media. This only reports what we were able to find; it does not prove that nobody has published such a result before.

## Use of AI

- The first counterexample found ($t=21$, length 1932) and its proof: Codex
- The generalisation to the theorem ($L(W_t)\le30t+13$ for every $t$), the counterexample for $t=9$, the program, the figure and the text: Claude (Claude Code, Opus 5.6)
- The counterexample $V$ of length 557: Codex (found during the first review before publication)
- Literature search: Claude (Claude Code, Opus 5.6); Codex also searched separately
- Checking of the proof: Claude (an agent other than the one that wrote this text; Opus 5.6) was given the Japanese version of the text and [1]. It found no error in the proof. The unclear passages and the inaccurate description of [1] that it pointed out were fixed. With programs of its own, written from the text alone, it computed $L(W_t)$ for $t\le12$ and $t=21$ by at least two methods. It also chose many common subsequences for $W_t$ and for random words, and confirmed for each of them what steps (1) to (4) of the proof of Lemma 2 say. Another agent compared the Japanese and English versions and reviewed the wording, and the points it raised were fixed
- First review before publication: Codex and Gemini reviewed the version without $V$. Codex is also the AI that produced the first counterexample and its proof. Neither reported an error in the proof. Codex’s verdict was “publish after corrections”. Gemini’s verdict was “better not to publish”, on the grounds that it could not confirm the results of the computations. After the review, $V$ was added and inaccurate statements were corrected, based on the comments from Codex
- Second review before publication: Codex, Gemini, Claude (Opus 5.6, an agent other than the one that wrote this text) and Claude (Fable 5.2) separately reviewed the version with $V$. None of them reported an error in the proof. Codex and the two Claude reviewers each wrote their own programs from the formulas in the text, computed the value in Lemma 1, $L(W_t)$ for every $t\le30$ and $L(V)$, and obtained the values stated here. They also searched for earlier work and found neither a proof of Conjecture 17 nor a counterexample to it. The verdict of these three was that the text could be published as it was. Gemini could not run programs or browse the web, so it did not check these values or the related work. Its verdict was that it could not reach a conclusion, with the opinion that the text could be published if the points it could not check were as stated. After the review, some explanations (including some in the proofs of Lemmas 1 and 2) and references were improved, based on the comments, and another Claude agent checked the changed passages. The theorem, the method of proof, the program and the data were not changed
- The model versions of Codex and Gemini were not recorded
- Checked by a human: nothing so far

## Not yet checked

- No expert has checked the proof. It has been checked only by AI systems.
- We do not know the minimum length of a counterexample for $k=4$. The word $V$ above has length 557, and according to the computation in [2], there is no counterexample of length at most 40. We have not examined the lengths in between in detail.
- For each $k\ge5$, we do not know whether the conjectured bound holds.
- For $k=4$, we look for constants $\alpha$ and $d$ such that $L(w)\ge\alpha n-d$ for every word $w$ over four letters without equal adjacent letters, where $n$ is the length of $w$. We do not know how large $\alpha$ can be. Keeping only the most frequent letter shows that $\alpha=\frac14$, $d=0$ works. By the theorem, no $\alpha>\frac{15}{46}$ works, whatever $d$ is.
- We did not have access to the full texts of the published version of [1] and of [4]. The conjecture and the numbers of the cited statements are taken from the arXiv version (v1) of [1], and the content of [4] was checked in its zbMATH review.

## References

1. C. Müllner, A. Ryzhikov, *Palindromic Subsequences in Finite Words*, [arXiv:1901.07502v1](https://arxiv.org/abs/1901.07502v1) (2019). Published in: Language and Automata Theory and Applications (LATA 2019), Lecture Notes in Computer Science 11417, 460–468, [doi:10.1007/978-3-030-13435-8_34](https://doi.org/10.1007/978-3-030-13435-8_34).
2. T. Bezabeh, *The two shortest counterexamples to a palindrome bound*, GitHub [bezthom/palindrome-36](https://github.com/bezthom/palindrome-36) (2026). We used the version of 20 December 2026 (commit 0c9d08c). The computation for Conjecture 17 is in the folder [adjacent](https://github.com/bezthom/palindrome-36/tree/0c9d08c26a97fda1c328220bce10d0801a472945/adjacent) (the note there is titled *How much of a word can you keep to make a palindrome?*).
3. E. Csóka, Z. L. Blázsik, Z. Király, D. Lenger, *Upper bounds for the necklace folding problems*, Journal of Combinatorial Theory, Series B 157 (2022), 123–143, [doi:10.1016/j.jctb.2022.05.012](https://doi.org/10.1016/j.jctb.2022.05.012).
4. J. Petr, J. Soukup, *On longest palindromic subwords of finite binary words*, Discrete Mathematics 344 (2021), 112493, [doi:10.1016/j.disc.2021.112493](https://doi.org/10.1016/j.disc.2021.112493).
5. T. B. Hughes, *A 36-letter counterexample to a palindromic-subsequence conjecture of Müllner and Ryzhikov*, Zenodo (2026), [doi:10.5281/zenodo.25324743](https://doi.org/10.5281/zenodo.25324743). This DOI leads to the latest version, which on 30 December 2026 was version 5, published on 28 December 2026.
