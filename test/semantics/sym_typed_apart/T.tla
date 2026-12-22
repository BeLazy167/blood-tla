---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == Permutations({A_1, a}) \cup Permutations({B_1, b})
Init == x = <<A_1, none>>
Next == \/ x' = <<A_1, B_1>>
        \/ x' = <<b, a>>
====
