---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, Q, a, b, c, d, e, u, v, w, none, A_1, A_2, A_3, B_1, B_2
VARIABLE x
R == {(a :> b @@ b :> c @@ c :> a), (a :> a @@ b :> b @@ c :> c)}
Sym == R
Init == x \in [P -> 0..2]
Next == x' \in {x}
====
