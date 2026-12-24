---- MODULE T ----
EXTENDS Integers, Sequences, TLC
CONSTANTS m1, A_t
VARIABLE x
Init == x = <<>>
Next == x' = [x EXCEPT !["zz"] = 7]
====
