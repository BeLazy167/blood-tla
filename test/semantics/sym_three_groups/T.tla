---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
Sym == Permutations({a, b}) \cup Permutations({c, d}) \cup Permutations({u, v})
Init == x = <<a, c, u>>
Next == \E i \in {a, b}, j \in {c, d}, k \in {u, v} : x' = <<i, j, k>>
====
