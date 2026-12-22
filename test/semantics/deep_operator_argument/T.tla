---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Fold(_, _, _)
Fold(Op(_, _), z, S) == IF S = {} THEN z ELSE LET x == CHOOSE x \in S : TRUE IN Op(x, Fold(Op, z, S \ {x}))
Max(a, b) == IF a > b THEN a ELSE b
VARIABLES S, k
Init == S = {} /\ k = 0
Next == \E x \in 1..4 : S' = S \cup {x} /\ k' = Fold(Max, 0, S') + Fold(LAMBDA a, b : a + b + k, 0, S)
Inv == k < 200
C == k < 60
====
