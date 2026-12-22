---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1
Spec == LET N == Next IN Init /\ [][N]_x
Inv == x \in {0, 1}
====
