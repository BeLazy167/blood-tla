---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Ap(Op(_)) == Op(0)
G(n) == n + x
F == [n \in Nat |-> Ap(G)]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[0] = 1
====
