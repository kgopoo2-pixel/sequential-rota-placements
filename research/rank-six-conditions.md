# Three ways to restrict six basis rows

[Research overview](README.md) · [Verification code](check.py)

Take six basis rows of a rank-six matroid. Work on their 36 labelled occurrences, replacing repeated elements by parallel copies. Define

* $e$ to be the number of dependent triples drawn from three different rows,
* $f$ to be the maximum number of occurrences in a rank-four flat,
* $h$ to be the maximum number of occurrences in a hyperplane.

There are $\binom{6}{3}6^3=4{,}320$ rainbow triples. A triple containing a parallel pair counts even though it need not itself be a circuit.

## What the project reports

| Hypothesis | Status in this repository |
|---|---|
| Every rainbow four is independent | [Earlier manuscript and proof generator](../rank-six/README.md) |
| $e\le 4$ | Internal computer-assisted result, called W4. The full chain of reductions and refutations is not included here. |
| $f\le 7$ | Called Q. The full implication from Q to a partition is open in this project. |
| $h\le 10$ | Internal computer-assisted result for basis rows. The [general proof](hyperplanes.md) starts at rank seven. |

The first condition implies $e=0$ since a dependent triple would extend to a dependent four by choosing any occurrence in a fourth row. W4 allows some dependent triples. Any parallel pair between rows would already give 24 dependent triples, one for each possible third entry, so such a pair cannot occur under W4.

A different internal result under Q uses the set $T$ of occurrences lying in a parallel pair or a rainbow circuit of size three. It gives a partition when $\lvert T\rvert\le9$. Merely adding a third element to a parallel pair does not put that element in $T$. The supporting proof archive for this result is also outside this release.

## Eight examples at the three thresholds

**Proposition.** All eight combinations in

$$
(e,f,h)\in\{4,5\}\times\{7,8\}\times\{10,11\}
$$

occur, each with a partition. Thus none of the three conditions $e\le4$, $f\le7$, $h\le10$ implies either of the other two. The examples test the hypotheses independently. They give no counterexample to a partition theorem.

Take the labels $E=\{0,\ldots,35\}$ and put $i+6j$ in row $i$, slot $j$, with both indices starting at zero. Let

$$
A=\{0,1,2,3\},\quad B=\{4,5,6\},\quad
F=\{0,\ldots,f-1\},\quad H=\{0,\ldots,h-1\}.
$$

Choose $s=3$ for four events and $s=2$ for five. Start with $U_{2,4}$ on $A$ and $U_{s,3}$ on $B$ in direct sum. Add the elements of $F\setminus(A\cup B)$ freely as coloops, then truncate to rank four. Adjoin the elements of $H\setminus F$ as coloops and truncate to rank five. Finally adjoin $E\setminus H$ as coloops and truncate to rank six. Thus the rank of a set $X$ is the minimum of the four quantities

$$
\begin{aligned}
&\min(2,|X\cap A|)+\min(s,|X\cap B|)+|X\setminus(A\cup B)|,\\
&4+|X\setminus F|,\qquad 5+|X\setminus H|,\qquad 6.
\end{aligned}
$$

Only the first quantity can make a triple dependent. All four triples of $A$ are rainbow, and so is $B$, which contributes one more exactly when $s=2$. The first quantity is at least $|X|-3$. Hence a set of rank at most four has size at most $\max(7,f)=f$, and a set of rank at most five has size at most $\max(8,f+1,h)=h$. The sets $F$ and $H$ attain these bounds and have ranks four and five respectively, so both are flats.

Each row takes at most one label from $A$, one from $B$ and two from $H$. For a column obtained by choosing slot $j=(i+k)\bmod 6$ in row $i$ for fixed $k$, each slot index occurs once. The column therefore meets $A$ in at most one entry and $H$ in at most two, since $H$ uses only slots zero and one. This also bounds its intersection with $B$ by two, which suffices since $s\ge2$. The rank formula now gives six for each row and each column. Varying $k$ uses every label exactly once.

The function `separation()` in [check.py](check.py) counts all rainbow triples in each example and checks the rows, columns and both maxima. Outside $H$, rank depends only on the number of chosen elements. Six elements there already have rank six, so only counts zero through five need checking.

## Why an event count does not measure distance to a solution

For any three specified rows, at least $6\cdot5\cdot4$ ordered choices are independent. After choosing $r$ independent elements their closure meets the next basis in at most $r$ elements. Consequently

$$
e\le \binom63 (6^3-6\cdot5\cdot4)=1{,}920.
$$

Six copies of the same basis attain this bound, and cyclic shifts immediately give six basis columns.

## The remaining local question

Assume Q. Call an arrangement with five basis columns and a sixth column $U$ of rank five a *witness*. Its unique circuit has size $m$. Write $H_U=\operatorname{cl}(U)$, counted among all 36 occurrences.

If there is a witness with $m=5$ and $|H_U|=6$, must the same input admit a partition or a witness with $m=6$? There is no size bound on the latter closure. Having a six-element circuit somewhere is insufficient. The other five columns must simultaneously be bases. Even the requested six-circuit witness would still leave one deficient column.
