---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
T == {(a :> c), (b :> c)}
Sym == T
Init == x \in SUBSET P
Next == x' \in SUBSET P
====
