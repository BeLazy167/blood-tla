---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = <<>>
Next == x' = <<>>
Inv == [x EXCEPT !["a"] = 1] = <<>>
====
