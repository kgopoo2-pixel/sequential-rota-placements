# Six rainbow bases from independent rainbow fours

**Unsigned research draft · 18 December 2026**  
[Regenerate and check the twelve refutations](#7-reproduction) · [Reference clauses](axioms.py) · [Direct checker](audit.cpp)

**Theorem.** Arrange six labelled bases of one rank-six matroid as rows. Suppose every choice of one occurrence from each of any four distinct rows is independent. Then one can permute the entries in each row so that all six columns are bases.

The theorem applies over every field and to matroids with no linear representation. In particular it covers rank-six matroids of girth at least five. All six bases are given together. The unrestricted rank-six case is outside this result.

## 1. Strategy and related work

Call a set *rainbow* if it uses at most one entry per row. Repeated elements are treated as separate parallel copies. For $n$ labelled bases of rank $n$, write

$$
D=\sum_{\text{columns }X}(n-r(X)).
$$

Under independence of every rainbow $(n-2)$-set, Sections 2 and 3 reduce to $D\le1$ and prepare the last defect by swaps within rows. When $D=1$, let $X$ be the deficient column. The progress measure $k$ is the maximum number of entries in any single other column outside the span of $X$. Unless a solution has already been reached, we can start with $k\ge3$.

In rank six we use three-column changes to finish or strictly increase $k$ while preserving $D=1$. The computer-assisted step is a set of twelve Boolean refutations on eighteen labels. It involves no enumeration of fields.

[Geelen and Humphries](https://doi.org/10.1137/060655596) treat paving matroids, even allowing different matroids at different destinations. [Kirchweger, Scheucher and Szeider](https://doi.org/10.4230/LIPIcs.SAT.2022.4) use SAT for rank four and rank five with girth at least four. [Uyar's rank-five proof, v2, Sections 4–5](https://doi.org/10.5281/zenodo.25128724) is a particularly close precedent. It obtains a near solution and uses certified three-column repairs on fifteen labels with an increasing score. We use the same broad strategy. Here the initial reduction, the progress measure, the choice of the third column and the incidence tests address rank six under the stated hypothesis. [Lin](https://hexagonmath.org/pdf/2612.01857v1) treats disjoint bases in split matroids and paving or dual-paving simplifications. Section 8 gives an example outside those hypotheses.

## 2. Reaching a single defect in rank $n$

Assume $n\ge4$ and independence of every rainbow $(n-2)$-set, hence also of shorter ones by extension. Write $H_X=\operatorname{cl}X$ and $H_t(Y)=\operatorname{cl}(Y-y_t)$. A row is active in a column if deleting its entry leaves the rank unchanged. A column of rank $n-2$ has every row active. At rank $n-1$ its unique circuit has size $n$ or $n-1$. In the latter case call the column short and the sole inactive row its exception. For subsets of an independent set, the closures intersect in the closure of the common subset by submodularity.

Consider a component connected by single within-row swaps preserving $D$, with no swap to smaller $D$ anywhere in it. We prove $D\le1$. A swap at a row active in both deficient columns cannot send an entry outside the opposite span, since it would raise at least one rank without any loss.

**Excluding rank $n-2$.** Suppose $X$ has rank $n-2$ with span $J$. If $Y$ is a basis column with $y_t\notin J$, swap at $t$. The new $X$ has rank $n-1$ with exception $t$. The new $Y$ must have rank $n-1$ and span $H_t(Y)$. At least $n-2$ unchanged rows are active in both. Their original $X$-entries lie in $H_t(Y)$ and span $J$. Intersect these hyperplanes over the outside positions of $Y$. At most two entries of $Y$ can be outside $J$. Each other deficient column contributes at most one by the active-row rule. Thus at most $2(n-1)$ labels lie outside $J$, whereas the row bases require $2n$.

**Excluding two deficient columns.** For deficient $X,Z$, every $z_i$ with $i$ active in $X$ lies in $H_X$. Otherwise a swap repairs $X$ and either lowers $D$ or produces the excluded rank. If the spans differ, both columns must therefore be short with the same exception $e$. Indeed the single outsider in each direction must be inactive in its own column too, since the other entries belong to the opposite span. Both circuits span $J=H_X\cap H_Z$ of rank $n-2$.

Fix $X$. Its at least $n-1$ active rows need outsiders from at most $n-2$ basis columns. Some such $Y$ has two, at active $i,j$. Separately swap at either $t=i,j$. This repairs $X$ and leaves the new deficient column spanning $L_t=H_t(Y)$ with $x_t\in L_t$. Both $L_t$ differ from $H_X$ and from one another.

If all deficient spans were equal, the untouched $Z$ would force its exception to be $j$ after the first choice and $i$ after the second, since $y_j$ or $y_i$ remains outside $H_X$. Otherwise choose $Z$ with distinct span. Both $L_i,L_j$ contain $J$ by comparison with $Z$, even if one equals $H_Z$. Hence

$$
\operatorname{cl}(Y-\{y_i,y_j\})=L_i\cap L_j=J.
$$

Since $x_i\in J$, the new exception after swapping $i$ is $j\ne e$. Therefore $L_i=H_Z$. Likewise $L_j=H_Z$, impossible.

## 3. A third outsider

At $D=1$ let $X$ be the unique deficient column, $H=H_X$. Each other column $Y$ is a basis, called a donor. Write $S(Y)=\{i:y_i\notin H\}$, including any exceptional row. Every row is a basis, so the $n-1$ donors supply at least $n$ outsiders. Thus $k=\max_Y |S(Y)|\ge2$.

We claim that single swaps preserving $D$ can reach either a board admitting a final swap or one with $k\ge3$. Suppose the contrary throughout the component. Call donors with one and two outsiders singles and doubles. There is always a double.

**A double determines a flat.** Let $S(Y)=\{i,j\}$ with $i$ active in $X$. Swap $i$. The resulting $X^i$ is a basis and $Y^i$ is deficient with span $H_i(Y)$. Since $y_j\notin H$, the two hyperplanes are distinct, and

$$
U=H\cap H_i(Y)=\operatorname{cl}(Y-\{y_i,y_j\}),\qquad x_i\in U.
$$

In the reverse direction the donor $X^i$ contains $y_i$ outside $H_i(Y)$ and every entry of $X$ outside $U$ is retained and lies outside $H_i(Y)$. The cap of two permits at most one such entry of $X$. Its rank forces exactly one. This is a coloop in $X$, since deleting an active entry would still span $H$. Thus $X$ is short with circuit span $U$. Likewise $Y^i$ is short with exception $j$ and circuit span $U$.

At every board in this component the deficient column is therefore short. Write $J$ for its circuit span. Each double has precisely $n-2$ entries in $J$.

**Singles.** If a single has its outsider in an active row, swap there. Its unchanged $n-1$ entries span $H$, so the deficient span stays fixed. An untouched double forces the same circuit flat $J$. Thus at least $n-2$ unchanged entries of the original single belong to $J$.

If the only outsider of a single $Z$ is at the exception $e$, the other $n-2$ donors must serve $n-1$ active rows. Some double has both outsiders $i,j$ active. Swap at $i$ in this double. The new deficient span meets $H$ in $J$, its circuit still spans $J$, and the exception becomes $j\ne e$. Apply the preceding cases to the unchanged $Z$. If its only new outsider is at $j$, its entries outside rows $e,j$ lie in both spans, hence in $J$.

Consequently at most $1+2(n-1)$ labels lie outside $J$. Its rank is $n-2$, so the row bases require $2n$. This contradiction proves the claim.

## 4. A local alternative on eighteen labels

Return to six rows and independence of every rainbow four. Consider a board with $D=1$, $k\ge3$ and a maximizing donor $Y$ on this board.

**Three-column lemma.** Choose a third column $Z$ by the rule below. Permuting the entries of $X,Y,Z$ within their rows gives either three basis columns, or two bases and a rank-five column such that one of the two bases has more than $k$ entries outside the rank-five span.

If no partition exists, Sections 2–3 give a board with $D=1$ and $k\ge3$. Maximize $k$ over **all** such boards. The lemma contradicts either nonexistence or maximality. Constructively, at most four such block changes suffice after preparation since $k$ starts at 3 or higher and never exceeds 6. There is no deficit bound on intermediate single swaps inside a block.

### Row normalization

Number rows $0,\ldots,5$ with the $k$ outsiders of $Y$ first. Set $e=-1$ when $X$ has no exception. Otherwise put its exception at $k-1$ if among the outsiders and at 5 if among the others. Rows 0 and 1 are active. This gives eleven profiles.

Split $(k,e)=(4,3)$ into two cases. On rows $0,1,2$ draw an arc $i\to j$ for $i\ne j$ if $x_i\in H_j(Y)$. If a vertex has two incoming arcs, put it at 0 (case 4p). Otherwise, if an arc exists, permute the three rows to put one at $1\to0$. If there are no arcs, leave the order unchanged. The last two possibilities form case 4n.

### Selecting the third column

Except in 4p, form the mixed basis

$$
D_*=\{x_0,x_3,x_4,x_5,y_0,z_0\}.
$$

The four $X$-labels are independent. Adding $y_0$ raises rank to five. The basis in row 0 contains a label $z_0$ outside that hyperplane, different from $x_0,y_0$. Its column $Z$ is a basis since $D=1$. Note the three occurrences from row 0 in $D_*$.

In 4p take $z_4$ outside $H_X$ from the basis in row 4. Both $x_4,y_4$ lie inside. This again supplies a third basis column. No claim about $D_*$ is used here.

## 5. From failure to Boolean clauses

Assume the local alternative fails. We give a necessary truth assignment for [the reference clauses](axioms.py). Only this implication is needed. Give $x_i,y_i,z_i$ the tokens $3i,3i+1,3i+2$. Call a rainbow six a word.

| Atom | Count | Meaning |
|---|---:|---|
| $B(C)$ | 729 | The word $C$ is a basis. |
| $P(p)$ | 1,458 | The rainbow five $p$ is independent. |
| $W(p,a)$ | 14,580 extra | $p+a$ is a basis, for $a\notin p$. Use $B(p+a)$ itself if rainbow. |
| $U(C,a)$ | 8,748 | $C$ has rank five and $a$ lies outside its span, for $a\notin C$. |
| $V(m,\{c,d\})$ | 220 | In a selected partition, $m$ is dependent and $c,d$ are bases. Omitted when $k=6$. |

**Extensions.** $W(p,a)$ implies $P(p)$. If $P(p)$ holds, each of $Y,Z$ and, when selected, $D_*$ contains some $a\notin p$ with $W(p,a)$. For fives $p,q$ differing only in one physical row, the two extensions to their union agree. If both fives are independent and their union is dependent, they span the same flat. Hence their other outside tests agree. To infer $W(q,a)$ from $W(p,a)$ the guard $P(p)$ is redundant, and conversely.

**Deletions.** A basis has six independent deletions. A rank-five word has at least five, exactly on its unique circuit. A rank-four word has none. Thus any one independent deletion precludes two others both being dependent. When $B(C)$ is false, require $U(C,a)=W(p,a)$ on each independent five-deletion $p$ of $C$. On other deletions $W$ is false automatically.

**Physical rows.** For a basis $C$, label $a$ has support at $j$ if $W(C-c_j,a)$ holds. For basis words using only $X,Y$, and for $Z$ itself, each unused label in row $i$ has support outside $i$. For each $j\ne i$ at least one of the two unused labels has support outside $\{i,j\}$. Otherwise two or three members of the original row basis would lie in a flat of rank one or two.

**Initial conditions.** Require $X$ dependent and $Y,Z$ bases. Then $P(X-x_i)$ holds exactly for active rows. Test outside status by $W(X-x_0,y_i)$, true precisely for $i<k$. An arc $i\to j$ is the negation of $W(Y-y_j,x_i)$. In 4n any arc implies $1\to0$, any double target implies $2\to0$, and these two arcs cannot coexist. This follows from the normalization. Case 4p requires both arcs and $W(X-x_0,z_4)$.

**Mixed-basis tests.** For rules 1 and 2 in the table below take a basis word $C$ with zero, five or six labels from $Z$. Put $L=C\setminus D_*$, $R=D_*\setminus C$ and $d=|L|=|R|$. For any nonempty $S\subseteq L$ and $Q\subseteq R$ with $|S|+|Q|=d+1$, require some $W(C-s,q)$ with $s\in S,q\in Q$. Otherwise each $q$ belongs to the intersection of the hyperplanes spanned by $C-s$ for $s\in S$. This puts the independent set $(D_*\cap C)\cup Q$ of size $7-|S|$ in the rank-$(6-|S|)$ span of $C\setminus S$.

**Complete partitions.** For every partition into three rainbow words, forbid all three being bases. Sort the destinations by the label used in row 0. The other five rows independently permute their three labels, giving exactly $6^5=7,776$ unordered partitions. This sorts the outputs of one block. It does not limit earlier swaps.

**One designated word.** For $k<6$ retain partitions $(m,\{c,d\})$ with $m=X$ or one of $c,d$ equal to an original column. The latter condition gives $3\cdot64-3=189$ choices after subtracting duplicates. The former adds $32-1=31$, giving 220. Impose

$$
\neg B(m)\land B(c)\land B(d)\implies V(m,\{c,d\}).
$$

For each of the first two labels of $m$ in token order, write $p$ for its deletion. Under $V\land P(p)$ forbid any $k+1$ simultaneous $W(p,a)$ tests in $c$, and likewise in $d$. Indeed $p$ then spans $m$, so a violation would give the second conclusion of the lemma. At rank four no deletion activates this bound. No bound is used if several words are deficient. These selected tests suffice because a real failure would pass all of them.

## 6. Checking the twelve cases

The reference generator checks the 294 labelled choices of outside set and exception, including no exception, and all 64 directed graphs for the split profile. It validates a bijection between variable numbers and atoms and reconstructs the 220 selected partitions. There are 370,635 common clauses before the case-specific additions.

| Case | $k$ | $e$ | Rule | Variables | Reference clauses | Retained proof lines |
|---|---:|---:|---:|---:|---:|---:|
| 6s | 6 | 5 | 1 | 25,515 | 377,789 | 35,657 |
| 6f | 6 | −1 | 1 | 25,515 | 377,789 | 14,101 |
| 5a | 5 | 4 | 0 | 25,735 | 373,205 | 14,248 |
| 5s | 5 | 5 | 0 | 25,735 | 373,205 | 7,186 |
| 5f | 5 | −1 | 0 | 25,735 | 373,205 | 707 |
| 4s | 4 | 5 | 0 | 25,735 | 377,605 | 3,869 |
| 4f | 4 | −1 | 0 | 25,735 | 377,605 | 3,470 |
| 4n | 4 | 3 | 2 | 25,735 | 383,299 | 12,768 |
| 4p | 4 | 3 | 3 | 25,735 | 376,150 | 4,608 |
| 3s | 3 | 5 | 1 | 25,735 | 391,209 | 1,003 |
| 3f | 3 | −1 | 1 | 25,735 | 391,209 | 1,690 |
| 3a | 3 | 2 | 0 | 25,735 | 385,525 | 23 |

Rule 0 uses the mixed basis without extra support tests. Rule 1 includes them. Rule 2 adds the 4n conditions to rule 1. Rule 3 uses the row-4 witness and two arcs in place of the mixed basis.

Each proof line is a disjunction written as signed variable numbers, terminated by zero. Temporarily falsify all literals of this disjunction. Whenever every literal but one in an existing clause is false, force the remaining unset literal. A contradiction proves the proposed disjunction. Remove temporary assignments and append the justified clause. Inductively each addition follows from the input. The last line, a lone zero, is the empty disjunction. It certifies a conflict without assumptions.

In the internal run the twelve raw proofs had 230,394 lines. Trimming to the backward dependencies gave the 99,330 lines reported above. Two implementations accepted the trimmed proofs. Repeating the searches and trimming reproduced them byte for byte. This rules out the necessary assignment in every case, proving the three-column lemma and hence the theorem. The reduction to clauses remains a mathematical argument for human review.

## 7. Reproduction

This is a source distribution. The public procedure generates fresh raw proofs locally and checks them directly. No precomputed binary downloads are required. Use Python 3.10 or later with the standard library and a C++17 compiler accepting GCC-style flags. From the repository root run

```sh
python3 -B rank-six/check.py --keep rainbow-run
```

Use a new directory for `--keep`. Omitting that option uses temporary storage. For a single small test use `python3 -B rank-six/check.py --quick`. Only the complete run verifies all cases. Set `CXX` to a compiler executable if needed. Keep assertions enabled.

- [derive.cpp](derive.cpp) and [sparse.hpp](sparse.hpp) construct and search an incidence formula. Each [case](inputs/cases.json) gives the name, $k$, exception and rule. Search emits integer-to-atom maps and proof lines.
- [axioms.py](axioms.py) generates the reference clauses independently from sets of occurrences. The 3a variable map supplies a complete numbering. The numbering must be bijective for the specified atom domains. At $k=6$ the final 220 variables are unused. No asserted clause is read from the searcher.
- [audit.cpp](audit.cpp) verifies the raw proof against the reference formula. Watched literals suggest clauses to inspect. Every propagation and clause conflict must be justified by scanning the immutable clause. A limit, a crash or a searcher's UNSAT message alone proves nothing.
- [check.py](check.py) automates these steps. Its output reports **raw** lines. Trimming was used for the internal comparison only. Search order and lengths need not match to give a valid proof.

For example, these individual commands reconstruct the smallest case on a POSIX system.

```sh
cd rank-six
d=$(mktemp -d)
c++ -std=c++17 -O2 derive.cpp -o "$d/derive"
c++ -std=c++17 -O2 audit.cpp -o "$d/audit"
"$d/derive" 3 2 0 "$d/3a"
python3 -B axioms.py "$d"
"$d/audit" "$d/3a.cnf" "$d/3a.rup"
```

Inputs have a header giving variable and clause counts. Proofs have no header. Sets in the symbol map are bit masks on the eighteen tokens. A line of the map gives the type, argument masks and integer ID. The public source-only packaging and its driver await a fresh end-to-end replay. The counts above report the internal runs.

## 8. Scope and construction

**Example separating hypotheses.** Choose 24 distinct field elements $t_{ij}$ for $0\le i<6,0\le j<4$. Write $u(t)=(1,t,t^2,t^3,0,0)$. In row $i$ take the four $u(t_{ij})$ and also $u(t_{i0})+e_5$ and $u(t_{i0})+e_6$, with axes numbered from 1 to 6. Each row is a basis by subtraction. Any rainbow four are independent by projecting to the first four coordinates. Every choice of five rows supplies a dependent rainbow five using only horizontal vectors.

All labels are projectively distinct. The horizontal restriction is uniform of rank four. It is connected, and the horizontal and lifted copies of two rows' first parameters form a four-circuit for each shared lift direction. Their differences agree and every triple in the circuit is independent. Thus the matroid is connected and fails to be paving. The 24 horizontals form a cyclic flat strictly inside the proper cyclic flat obtained by adding all six $e_5$-lifts. Both are closed by their coordinate supports and are unions of circuits. This excludes split matroids by [Ferroni and Schröter, Definition 2.1](https://doi.org/10.1007/s00026-022-00628-w). The larger flat is a hyperplane, with complement a six-element circuit of the rank-30 dual. The dual therefore fails to be paving. This example separates hypotheses only.

**Selecting actual permutations.** Search the component of equal-deficit swaps for a strict drop while $D>1$. At $D=1$ search similarly for completion or $k\ge3$. All 90 swaps are available and the full array of original slots is the state. Sections 2 and 3 ensure termination. Then choose the three columns as in Section 4 and test their 7,776 assignments. Accept a completion or the indicated strict increase of $k$.

If $\rho(r)$ is the physical row represented by row $r$, $T$ the three current destinations and $a_{ij}$ the original slot used by row $i$ at $j$, apply the local permutations $p_r$ by

$$
a'_{\rho(r),T_h}=a_{\rho(r),T_{p_r(h)}}.
$$

Other entries stay put. The final row lists give the desired permutations. This is a finite selector, with no assertion of a practical worst-case time bound.

*OpenAI systems contributed substantially to the mathematics, writing, search and verification code. This unsigned draft is offered for feedback. There is no claim of priority, full formalization, or independent external review.*
