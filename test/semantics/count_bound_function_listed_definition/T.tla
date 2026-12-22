---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Dq == Nat \cup {x}
Init == x \in {0, 1, 2}
Next == x' = x
Inv == DOMAIN [a \in Dq |-> 1] = {1}
====
