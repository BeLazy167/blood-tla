---- MODULE T ----
EXTENDS Integers, Sequences, TLC
CONSTANTS m1, A_t
VARIABLE x
Init == x = [[a |-> 1] EXCEPT !.a = 2]
Next == x' = [x EXCEPT !["zz"] = 7]
====
