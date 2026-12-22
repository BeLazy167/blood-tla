---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS m, n
VARIABLE x
Init == x \in {m, n, 3}
Next == x = m /\ m \notin {1, 2} /\ x' = n
====
