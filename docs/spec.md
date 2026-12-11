# Problem specification

## Shared model

A complete DFA is a tuple (Q, Σ, δ, q₀, F) with a nonempty finite state set Q, finite alphabet Σ, total function δ from Q × Σ to Q, start state q₀ in Q and accepting set F ⊆ Q. Extend δ to words by δ*(q, ε) = q and δ*(q, wa) = δ(δ*(q, w), a). A word w belongs to L(D) exactly when δ*(q₀, w) is accepting.

In JSON the alphabet is an ordered array of distinct single-character strings (Unicode code points). Words are strings over that alphabet; the empty string represents ε. States are numbered from zero. Row q, column j of the transition table gives δ(q, alphabet[j]). Each entry must name a declared state. An empty alphabet is valid and admits only ε.

## Bounded learning

Given finite positive and negative samples P, N ⊆ Σ* and a positive integer B, find a complete DFA A of minimum size among those with at most B states satisfying P ⊆ L(A) and N ∩ L(A) = ∅. Repeated samples with the same label have no effect. If a word has both labels, the constraints are inconsistent at every size.

```json
{"alphabet":["a"],"positive":["","aa"],"negative":["a"],"max_states":2}
```

A two-state witness starts in accepting state 0 and toggles states on each a. A single state would give ε and a the same label, so two is the minimum here. The success claim concerns sample consistency. Generalization to unseen words requires additional evidence.

Search n = 1 through B. A first satisfiable size certifies minimality only after all smaller sizes have been ruled out. Replay the decoded witness on every supplied word.

## Bounded intersection decomposition

Given a complete target D and a list of k ≥ 2 positive budgets bᵢ, seek complete components Aᵢ over the same alphabet with |Qᵢ| ≤ bᵢ such that for every w ∈ Σ*, w ∈ L(D) iff every Aᵢ accepts w. An encoding may allocate exactly bᵢ slots and leave surplus states unreachable. In the nontrivial decomposition experiment each budget must be strictly smaller than the number of reachable states in the minimal target. This rules out copying the target as a component; it does not require irredundancy.

```json
{"alphabet":["a","b"],"target":{"initial":0,"accepting":[0],"transitions":[[1,2],[0,3],[3,0],[2,1]]},"component_sizes":[2,2]}
```

Here states 0, 1, 2 and 3 record respectively neither count odd, only a odd, only b odd and both odd. Two two-state DFAs suffice: one toggles on a and the other on b. Each accepts the even state. Their intersection accepts ε and aabb and rejects ab. All four parity pairs are reachable and distinct: a suffix that restores one pair to even/even leaves any different pair rejecting.

A candidate must pass exact equivalence with D. Search the reachable product of the target and components by breadth first search. A disagreement occurs when target acceptance differs from the conjunction of component acceptances. Check the initial tuple first. A first disagreement yields a shortest distinguishing word (use alphabet order to break ties); replay it on D to label the next refinement. Exhausting the reachable tuples certifies equivalence.

## Result contract

- Learning success returns a reconstructed, sample-consistent DFA and its minimum size. Decomposition success returns reconstructed components and a verified equivalence result. DOT is a visualization of the returned automata.
- UNSAT means the stated constraints have no solution within the supplied budget. UNKNOWN covers timeout or interrupted search.
- Malformed input, unknown symbols, invalid budgets and incomplete transition tables are input errors. Solver or decoding failures are reported separately.

## Reference

Heule and Verwer, [Exact DFA Identification Using SAT Solvers](https://doi.org/10.1007/978-3-642-15487-4_7), ICGI 2010 (learning).
