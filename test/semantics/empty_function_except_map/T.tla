---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, n
Init == x = {[f EXCEPT !["a"] = 2] : f \in [{} -> {1}]} /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = {[(CHOOSE f \in x : f = <<>>) EXCEPT !["a"] = 2], <<1>>}
Inv == TRUE
====
