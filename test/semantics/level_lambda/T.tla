---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Ap(Op(_)) == [n \in Nat |-> Op(n)]
F == Ap(LAMBDA n : n + x)
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[0] = 1
====
