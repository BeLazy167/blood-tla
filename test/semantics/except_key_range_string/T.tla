---- MODULE T ----
EXTENDS Integers, Sequences, TLC
CONSTANTS m1, A_t
VARIABLE x
Init == x = [i \in 1..0 |-> i]
Next == x' = [x EXCEPT !["zz"] = 7]
====
