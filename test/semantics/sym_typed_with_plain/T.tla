---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == Permutations({A_1, a}) \cup Permutations({b, c})
Init == x \in {{A_1, A_2}}
Next == x' \in {{A_1, A_2}, {a, A_2}, {a, none}}
====
