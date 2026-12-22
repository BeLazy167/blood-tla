---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, n
Init == x = {f \in [{} -> {1}] : TRUE} /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = x
Inv == \E f \in {f \in [{} -> {1}] : TRUE} : f = <<>> /\ [f EXCEPT !["a"] = 2] = <<>>
====
