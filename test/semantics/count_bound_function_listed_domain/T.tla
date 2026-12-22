---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Dq == Nat \cup {x}
Init == x \in {0, 1, 2}
Next == x' = x
Inv == DOMAIN [a \in DOMAIN [m \in Nat |-> 1] |-> 1] = {1}
====
