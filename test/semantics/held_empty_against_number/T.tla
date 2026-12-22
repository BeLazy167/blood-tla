---- MODULE T ----
\* A function without arguments can be compared with a sequence, but not with a number.
EXTENDS Integers, Sequences
VARIABLES h, x
Init == h = <<>> /\ x = 0
Next ==
  /\ x' = IF h = [none \in {} |-> 0] THEN x + 1 ELSE x + 1
  /\ \/ x = 0 /\ h' = <<x>>
     \/ x = 1 /\ h' = <<<<1>>>>
     \/ x = 2 /\ h' = 5
====
