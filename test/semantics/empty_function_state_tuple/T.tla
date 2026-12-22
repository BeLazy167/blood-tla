---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = <<>>
Next == x' = [x EXCEPT !["a"] = 1]
Inv == TRUE
====
