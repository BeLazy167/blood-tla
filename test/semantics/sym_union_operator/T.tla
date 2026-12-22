---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == UNION {Permutations({a, b}), Permutations({u, v})}
Init == x \in {a, b, c, u, v}
Next == x' \in {a, b, c, u, v}
====
