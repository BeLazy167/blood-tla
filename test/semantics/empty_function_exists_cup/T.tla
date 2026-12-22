---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, n
Init == x = [{} -> {1}] \cup {<<1>>} /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = x
Inv == \E f \in [{} -> {1}] \cup {<<1>>} : f = <<>> /\ [f EXCEPT !["a"] = 2] = <<>>
====
