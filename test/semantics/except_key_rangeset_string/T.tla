---- MODULE T ----
EXTENDS Integers, Sequences, TLC
CONSTANTS m1, A_t
VARIABLE x
Init == x = (CHOOSE r \in [1..0 -> {1}] : TRUE)
Next == x' = [x EXCEPT !["zz"] = 7]
====
