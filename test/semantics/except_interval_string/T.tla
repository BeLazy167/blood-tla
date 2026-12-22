---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == [[i \in 1..2 |-> 0] EXCEPT !["a"] = 2] = <<0, 0>>
====
