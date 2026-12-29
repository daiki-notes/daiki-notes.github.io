# Counterexamples in every degree at least 4 to a conjecture on independent domination and maximal matchings

**Not peer reviewed.** The proof, the programs and the text were written by an AI system; see "Use of AI" below.

## Introduction

All graphs are finite and simple. An *independent dominating set* of a graph $G$ is a set $D$ of pairwise non-adjacent vertices such that every vertex outside $D$ has a neighbour in $D$. The smallest size of such a set is denoted by $i(G)$. A *maximal matching* is a set of pairwise disjoint edges to which no further edge can be added. The smallest size of such a set is denoted by $\mu^*(G)$. The following conjecture of TxGraffiti, a program that generates conjectures automatically, was published by Caro, Davila and Pepper [9, Conjecture 15] and is listed again by Davila, Brimkov and Pepper [1, Conjecture 3].

> If $G$ is an $r$-regular graph with $r>0$, then $i(G)\le\mu^*(G)$.

The statement in [1] also claims that the bound is sharp; here we consider only the inequality. The Lean version in the same paper assumes in addition that $G$ is connected. The graphs in the theorem below are connected, so they are counterexamples to both versions.

Both $i$ and $\mu^*$ add up over connected components. For $r=1$ every component is a single edge, and both values are 1. For $r=2$ every component is a cycle. A maximal matching is the same as an independent dominating set of the graph whose vertices are the edges, where two edges are adjacent if they share an endpoint. In a cycle the edges are adjacent to each other in the same pattern as the vertices, so both sides are equal ($\lceil n/3\rceil$ for a cycle of length $n$). So only $r\ge3$ is of interest. Counterexamples for $r=3$ [2] and for many larger degrees have already been published; see "Related work".

**Theorem.** For every integer $r\ge4$ there is a connected $r$-regular graph $G$ with $i(G)>\mu^*(G)$.

Together with the published counterexample for $r=3$ [2], this shows that the conjecture is true for all $r$-regular graphs only when $r=1$ or $r=2$.

Here are some small examples. All of them are connected.

| $r$ | Vertices | $\mu^*(G)$ | $i(G)$ |
|---:|---:|---:|---:|
| 4 | 135 | 42 | 43 |
| 5 | 208 | 60 | 61 |
| 6 | 82 | 24 | 25 |
| 8 | 142 | 40 | 41 |

The values in the table were computed with a solver for the graphs built by [check_regular.py](check_regular.py). The proof that $i(G)>\mu^*(G)$ does not use a computer.

## Construction and proof

The graphs are obtained by attaching *gadgets* to a *frame*. Throughout, $r\ge4$ and $m=\lfloor r/2\rfloor+1$. The graphs constructed here have only the edges that are mentioned.

![Left: a gadget. Right: a piece of a frame. Both for degree 4](structure-en.svg)

### Gadgets

A **gadget** is a graph on three disjoint vertex sets $X,Y,Q$, as follows.

- The set $X$ has $r-1$ vertices, and $Y$ and $Q$ together have $r$ vertices. The set $Q$ has one vertex if $r$ is odd and two vertices if $r$ is even.
- Every vertex of $X$ is adjacent to every vertex of $Y$ and of $Q$.
- The size of $Y$ is even. The vertices of $Y$ are divided into pairs, and the two vertices of each pair are adjacent.

The vertices of $X$ and $Y$ have degree $r$, and those of $Q$ have degree $r-1$. Each vertex of $Q$ will later receive one edge that leaves the gadget. The number of pairs in $Y$ plus the number of vertices in $Q$ is $m$.

### Frames

A **frame** is a graph whose vertices are divided into **ports** and **check vertices** such that the following hold.

- (a) Every check vertex has degree $r$, and all its neighbours are ports.
- (b) Every port has degree $r-1$. If $r$ is even, the number of ports is even.
- (c) For every set of pairwise non-adjacent ports, including the empty set, some check vertex has no neighbour in the set.

Given a frame, divide its ports in any way into groups whose size is the number of vertices in $Q$, and take one gadget for each group. The gadgets share no vertices with each other or with the frame. Join the vertices of $Q$ in each gadget to the ports of its group, one to one. Let $G$ be the resulting graph. Every new edge joins a vertex of $Q$ in some gadget to a port, and each vertex of $Q$ receives exactly one new edge, so $G$ is simple. The vertices of $Q$ and the ports now have degree $r$, so $G$ is $r$-regular. The adjacencies between ports and the neighbours of the check vertices are the same as in the frame. Let $b$ be the number of gadgets.

**Lemma 1.** If $G$ is obtained from a frame in this way, then $\mu^*(G)\le mb<i(G)$, no matter how the ports are divided into groups.

*Proof.* **$\mu^*(G)\le mb$.** In every gadget, choose the edges inside the pairs of $Y$ and the edges between $Q$ and the ports. These are $mb$ edges, and no two of them share an endpoint. The only vertices that are not endpoints are the vertices of the sets $X$ and the check vertices. The neighbours of a vertex of $X$ lie in $Y$ and $Q$, and the neighbours of a check vertex are ports. So no two of the remaining vertices are adjacent, and the chosen edges form a maximal matching.

**$i(G)>mb$.** Let $D$ be an independent dominating set. For each gadget, let $W$ be the set of all vertices in $X$, $Y$ and $Q$ together with the ports assigned to the gadget. These sets are disjoint and contain no check vertex. We first show that $D$ contains at least $m$ vertices of each set $W$.

- Suppose that $D$ contains a vertex of $X$. This vertex is adjacent to all of $Y$ and $Q$, so $D$ contains no vertex of $Y$ or $Q$. The neighbours of the vertices of $X$ all lie in $Y$ and $Q$, so every vertex of $X$ must belong to $D$. Hence $D$ contains at least $r-1$ vertices of $W$, and $r-1\ge m$ because $r\ge4$.
- Suppose that $D$ contains no vertex of $X$. For a pair $\{y,y'\}$ of $Y$, the neighbours of $y$ are $y'$ and the vertices of $X$, so $D$ contains $y$ or $y'$. For a vertex $q$ of $Q$ and the port $p$ joined to it, the neighbours of $q$ are $p$ and the vertices of $X$, so $D$ contains $q$ or $p$. These $m$ pairs are disjoint, so $D$ contains at least $m$ vertices of $W$.

Hence $|D|\ge mb$. Suppose that $|D|=mb$. Then $D$ contains no check vertex. The ports in $D$ are pairwise non-adjacent, so by (c) some check vertex $c$ is adjacent to none of them. All neighbours of $c$ are ports, so $c$ has no neighbour in $D$. Since $c$ is not in $D$ either, $D$ is not dominating, a contradiction. Therefore $|D|\ge mb+1$. ∎

### A frame for every degree

**Lemma 2.** For every integer $r\ge4$ there is a connected frame.

*Proof.* We first define a graph $H_0$. All vertices introduced below are distinct. Take a check vertex $c_0$. For each $i=1,\dots,r$ add the following.

- A port $p_i$, sets of ports $A_i$ (of size $r-2$), $B_i$ (of size 2) and $B_i'$ (of size 2), and check vertices $c_i$ and $c_i'$.
- Edges from $p_i$ to $c_0$ and to every vertex of $A_i$.
- All edges between $B_i$ and $B_i'$.
- Edges from $c_i$ to every vertex of $A_i$ and $B_i$, and from $c_i'$ to every vertex of $A_i$ and $B_i'$.

The degrees in $H_0$ are as follows.

| Vertex | Neighbours | Degree |
|---|---|---|
| $c_0$ | $p_1,\dots,p_r$ | $r$ |
| $c_i$ | $A_i$ and $B_i$ | $(r-2)+2=r$ |
| $c_i'$ | $A_i$ and $B_i'$ | $(r-2)+2=r$ |
| $p_i$ | $c_0$ and $A_i$ | $1+(r-2)=r-1$ |
| vertex of $A_i$ | $p_i$, $c_i$, $c_i'$ | $3$ |
| vertex of $B_i$ | $c_i$ and $B_i'$ | $1+2=3$ |
| vertex of $B_i'$ | $c_i'$ and $B_i$ | $1+2=3$ |

Now take $r-3$ copies of $H_0$. For each vertex of $A_i$, $B_i$ and $B_i'$, join every two of its $r-3$ copies by an edge. No other edges are added. The degree of these vertices increases by $r-4$ and becomes $r-1$. Let $H$ be the resulting graph. For $r=4$ we have $H=H_0$.

The degrees are as required in (a) and (b). Each copy contains $r(r+3)$ ports, so there are $(r-3)r(r+3)$ ports in total, which is even if $r$ is even.

To prove (c), suppose that $S$ is a set of pairwise non-adjacent ports and that every check vertex has a neighbour in $S$. Consider one copy, and from now on let $c_0,p_i,A_i,B_i,B_i',c_i,c_i'$ denote the vertices and sets in this copy. Edges between different copies join only ports, so all neighbours of a check vertex lie in its own copy. Since $c_0$ has a neighbour in $S$, the set $S$ contains some $p_i$. Then $S$ contains no vertex of $A_i$. Since $c_i$ and $c_i'$ also have neighbours in $S$, the set $S$ contains a vertex of $B_i$ and a vertex of $B_i'$. But these two vertices are adjacent, a contradiction.

In $H_0$, we can reach every $p_i$ from $c_0$, from there every vertex of $A_i$, from there $c_i$ and $c_i'$, and from these all vertices of $B_i$ and $B_i'$, respectively. For $r\ge5$, the copies of a vertex of $A_1$ are adjacent to each other. So $H$ is connected. ∎

**Proof of the theorem.** Attach gadgets to the frame of Lemma 2. Gadgets are connected because every vertex of $X$ is adjacent to every vertex of $Y$ and $Q$, and each gadget is joined to a port, so the resulting graph $G$ is connected. By Lemma 1, $i(G)>\mu^*(G)$. ∎

For $r=4$ there are 28 ports, 9 check vertices and 14 gadgets with 7 vertices each, so $G$ has $28+9+14\cdot7=135$ vertices.

### Smaller examples

Lemma 1 applies to every frame. For $r=5$ and for even $r\ge6$ there are the following small frames.

Both consist of pairs of sets of ports $P_j^0,P_j^1$, where every vertex of $P_j^0$ is adjacent to every vertex of $P_j^1$, together with check vertices. These sets are disjoint and contain all ports. For every set of pairwise non-adjacent ports and every $j$, at least one of $P_j^0$ and $P_j^1$ contains no vertex of the set.

**$r=5$ (208 vertices).** Take $j=1,\dots,5$ and sets $P_j^0,P_j^1$ of size 2. Denote the two vertices of $P_1^\alpha$ by $s_{\alpha0},s_{\alpha1}$. For $\alpha,\beta,\gamma\in\{0,1\}$ take a check vertex $c_{\alpha\beta\gamma}$ and join it to $s_{\alpha\beta}$ and to all vertices of $P_{2+\alpha}^\beta$ and $P_{4+\beta}^\gamma$. Its degree is $1+2+2=5$. The vertex $s_{\alpha\beta}$ and the vertices of $P_{2+\alpha}^\beta$ are adjacent to the check vertices $c_{\alpha\beta0},c_{\alpha\beta1}$, and the vertices of $P_{4+\beta}^\gamma$ to $c_{0\beta\gamma},c_{1\beta\gamma}$. So every port is adjacent to the two vertices of the set paired with its own and to two check vertices, and its degree is $2+2=4$. There are 20 ports, 8 check vertices and 20 gadgets with 9 vertices each, which gives $20+8+20\cdot9=208$ vertices.

For (c), choose $\alpha$ such that $P_1^\alpha$ contains no vertex of the given set, then $\beta$ such that $P_{2+\alpha}^\beta$ contains none, and then $\gamma$ such that $P_{4+\beta}^\gamma$ contains none. The check vertex $c_{\alpha\beta\gamma}$ has no neighbour in the set.

**Even $r\ge6$ ($2r^2+2r-2$ vertices).** Take $j=1,2$ and sets $P_j^0,P_j^1$ of size $r/2$. For each of the four pairs $\beta,\gamma\in\{0,1\}$ take check vertices that are adjacent to all vertices of $P_1^\beta$ and $P_2^\gamma$: one of them for each pair with $\beta=\gamma$, and $r/2-2$ of them for each pair with $\beta\ne\gamma$. Since $r\ge6$, there is at least one for each pair. Check vertices have degree $r$. A vertex of $P_1^\beta$ is adjacent to the $r/2$ vertices of the set paired with its own, to the one check vertex for $P_1^\beta$ and $P_2^\beta$, and to the $r/2-2$ check vertices for $P_1^\beta$ and $P_2^{1-\beta}$, so its degree is $r/2+1+(r/2-2)=r-1$. The same holds for the vertices of $P_2^\gamma$. There are $2r$ ports, $r-2$ check vertices and $r$ gadgets with $2r-1$ vertices each, which gives $2r+(r-2)+r(2r-1)=2r^2+2r-2$ vertices.

For (c), choose $\beta$ and $\gamma$ such that $P_1^\beta$ and $P_2^\gamma$ contain no vertex of the given set. There is a check vertex adjacent to all vertices of these two sets, and it has no neighbour in the given set.

Both frames are connected: the vertices of $P_1^0$ and $P_1^1$ can be reached from each other, every check vertex is adjacent to one of them, and every port is adjacent to a check vertex. So the graphs obtained by attaching gadgets are connected as well.

## Verification by computer

- [check_regular.py](check_regular.py) (Python standard library only) builds the graphs from Lemma 2 for $r=4,\dots,8$ and the smaller examples for $r=5,6,8,10,12$. It checks the degrees, connectedness, conditions (a), (b) and (c), the maximal matching, and the lower bound for each gadget. Condition (c) is checked for every set of pairwise non-adjacent ports that cannot be enlarged (for the graphs from Lemma 2, in each copy separately). This is enough, because removing ports from a set never reduces the number of check vertices that have no neighbour in it. The lower bound is checked once for each degree, because all gadgets have the same shape. We take one gadget together with the ports assigned to it and ignore the edges between ports. We go through the sets of vertices in order of size until we find an independent set that dominates every vertex of the gadget, and check that it has $m$ vertices. This is enough, because the vertices of an independent dominating set of $G$ that lie in this part always form an independent set that dominates every vertex of the gadget.
- [solver_check.py](solver_check.py) (uses the SCIP solver included in ortools) computes $i(G)$ and $\mu^*(G)$ for the four graphs in the table and compares them with the table. The solver receives only the vertices and edges, not the way the graph was built.
- [graph_r4.txt](graph_r4.txt) is the edge list of the 4-regular graph with 135 vertices, one edge per line. The ports are listed as $p_i$, $A_i$, $B_i$, $B_i'$ for $i=1,\dots,4$ in this order, and each gadget is assigned two consecutive ports of this list. This is not the order of the vertex numbers in the file: for example, $p_1$ is vertex 1, $A_1$ consists of 2 and 3, $B_1$ of 4 and 7, and $B_1'$ of 5 and 6.

Place the three files in the same folder and run the programs as follows. The file `graph_r4.txt` can also be generated with `python check_regular.py --write`.

```
python check_regular.py
python solver_check.py
```

Both were run with Python 3.11.9, the second one with ortools 9.15.6755. Their comments and messages are in Japanese; "OK" at the end of a line means that the checks were passed (`solver_check.py` prints it once, in its last line). The programs and data are released under the MIT License, and the text and figures under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The programs cover only finitely many degrees. For all $r$ the result rests on the proof above.

## Related work

On 29 December 2026 we searched arXiv, Zenodo, DataCite, GitHub and the general web. The following $r$-regular graphs with $i(G)>\mu^*(G)$ have been published. None of these sources claims to have been peer reviewed, and [2] and [5] state explicitly that they have not been.

| Source (2026) | $r$ |
|---|---|
| djma [2] (23 July; the earliest we found, 50 vertices) | 3 |
| rkka02 [3] (November; the smallest we found, 42 vertices) | 3 and all multiples of 3 |
| Butz [4] (5 September) | all multiples of 3 |
| Anonymous manuscript [5] (11 December) | all multiples of 3, 29, 32 and all $r\ge35$ |

Many other examples for $r=3$ are available. We confirmed with a solver that $i(G)=16$ and $\mu^*(G)=15$ for the graph in [2].

We found no example for the remaining degrees (4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26, 28, 31, 34), and [5] lists them as open. The theorem above gives examples for every $r\ge4$, including these, by a single construction. This only reports what we were able to find; it does not prove that nobody has published such examples before.

The constructions compare as follows. In [2], [4], [5], [6] and [7], unsatisfiable logical formulas are turned into graphs to obtain examples for $r=3$. In [3], [4] and [5] the vertices of cubic graphs are replaced by several copies in order to raise the degree. The papers [6] and [7] also study $i(G)-\mu^*(G)$ for general degrees, but neither contains an example of degree 4 or more.

The frames constructed here (those of Lemma 2 and of the smaller examples) can also be read as unsatisfiable formulas. In these frames the ports are divided into pairs of sets such that every vertex of one set is adjacent to every vertex of the other (in Lemma 2, $\{p_i\}$ and $A_i$, or $B_i$ and $B_i'$, within one copy). Regard each pair as a variable, its two sides as the two values of the variable, and each check vertex as the clause that lists the sides in which it has a neighbour. A set of pairwise non-adjacent ports meets at most one side of each pair, so it assigns values to the variables, possibly leaving some of them undetermined. The formula is unsatisfiable for the same reason as in the proof of (c), so some clause is not satisfied, and the corresponding check vertex has no neighbour in the set. This is condition (c). This use of unsatisfiable formulas is shared with [2], [4], [5], [6] and [7]. What is different is that gadgets, which are not part of the formula, are attached; they make the graph regular, and the lower bound is proved gadget by gadget.

[7, Problem 17] asks, as an open problem, whether there is an example of degree 4 or more among the graphs obtained from formulas alone, without anything like the gadgets. Such a graph has two adjacent vertices for each variable (the variable and its negation) and one vertex for each clause, joined to the variables and negations that occur in the clause. The variables in each clause are required to be different, so the graph contains no triangle. In the graphs of the theorem above, however, a vertex of $X$ and a pair of $Y$ form a triangle. So the theorem does not answer this question.

The *domination number* $\gamma(G)$ is the smallest size of a dominating set that need not be independent. Gupta [8] proved that $\gamma(G)\le\mu^*(G)$ for every $r$-regular graph with $r\ge7$ (stated there for the edge domination number, which equals $\mu^*(G)$). Since $\gamma(G)\le i(G)$, this is consistent with the theorem above.

## Use of AI

- The first counterexample found in this project (degree 5, 620 vertices) and the idea of attaching gadgets: Codex
- The generalisation to every degree at least 4, the proof, the programs, the figure and the text: Claude (Claude Code, Opus 5.6)
- Literature search: Claude (Claude Code, Opus 5.6); Codex also checked some of the references
- Checking of the proof: Claude (agents other than the one that wrote this text; Opus 5.6 and Fable 5.2), Codex and Gemini each checked the text independently. Codex and Gemini also reviewed the version prepared for publication, and after the points they raised had been fixed, a new Claude agent reviewed the revised version. None of these checks reported an error in the proof. They pointed out some unclear passages, gaps in the section on related work and a missing test in one of the programs; these have been fixed. Codex and Claude Opus 5.6 each rebuilt the graphs from the text alone and confirmed that they agree with the graphs built by the program, and that the values in the table are correct. In addition, Claude Opus 5.6 confirmed the values in the table, and Claude Fable 5.2 confirmed $i(G)$ for the four graphs in the table, by computations that do not use a solver.
- Checked by a human: nothing so far

## Not yet checked

- No expert has checked the proof. It has been checked only by AI systems.
- We have not tried to find the smallest counterexample for each degree.

## References

1. R. Davila, B. Brimkov, R. Pepper, *In Reverie Together: Ten Years of Mathematical Discovery with a Machine Collaborator*, [arXiv:2507.17780](https://arxiv.org/abs/2507.17780) (2025).
2. djma (GitHub account name), *TxGraffiti Conjecture 15/3 counterexample bundle*, [GitHub](https://github.com/djma/TxGraffiti-conjecture3-counterexample) (2026-07-23).
3. rkka02, *TxGraffiti Conjecture 3 — Disproved (42-Vertex Cubic Counterexample, Lean 4 Kernel-Verified)*, [GitHub](https://github.com/rkka02/pioneer/tree/main/problems/combinatorics/txgraffiti-3) (2026-11).
4. A. Butz, *Counterexamples to two conjectures on domination and minimum maximal matchings in regular graphs*, [GitHub](https://github.com/andrewbutz22-cosmic/cubic-domination-counterexamples) (2026-09-05).
5. Anonymous, *Deciding domination against a smallest maximal matching: an exact transfer from Max Cut, its complexity, and regular counterexamples in all large degrees*, [doi:10.5281/zenodo.25091735](https://doi.org/10.5281/zenodo.25091735) (2026-12-11).
6. Anonymous, *Bilateral Deficiency: Residual SAT Optimisation and Independent Domination in Regular-DIM Graphs*, [doi:10.5281/zenodo.21857209](https://doi.org/10.5281/zenodo.21857209) (2026-08-09).
7. H. Iwane, *Independent domination can exceed minimum maximal matching in cubic graphs: a counterexample to a TxGraffiti conjecture*, [doi:10.5281/zenodo.22924245](https://doi.org/10.5281/zenodo.22924245) (2026-09-23).
8. C. Gupta, *Domination versus edge domination in regular graphs of degree at least seven*, [arXiv:2608.22498](https://arxiv.org/abs/2608.22498) (2026).
9. Y. Caro, R. Davila, R. Pepper, *New results relating independence and matchings*, Discussiones Mathematicae Graph Theory 42 (2022), 921–935, [doi:10.7151/dmgt.2317](https://doi.org/10.7151/dmgt.2317). In the 2019 preprint [arXiv:1909.09093](https://arxiv.org/abs/1909.09093) the same conjecture is Conjecture 1.
