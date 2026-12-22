---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE f
Init == f = <<1, 2>>
Next == f' = [f EXCEPT ![5] = 0]
====
