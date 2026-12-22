---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x \in {0, 1, 2}
Next == x' = x
Inv == {{x}, {x, "a"}} = {1}
====
