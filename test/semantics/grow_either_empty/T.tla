---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES m, n
Init == n = 0 /\ (m = <<>> \/ m = [x \in {} |-> 0])
Next == n < 4 /\ n' = n + 1 /\ (IF n = 2 THEN m' = [m EXCEPT !["a"] = n] ELSE UNCHANGED m)
====
