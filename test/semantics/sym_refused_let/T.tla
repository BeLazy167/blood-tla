---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
E == {}
T1 == {(a :> b @@ b :> a)}
T2 == {<<a, b>>, <<b, a>>}
Sym == LET s == Permutations(P) IN s
Init == x \in P
Next == x' \in P
====
