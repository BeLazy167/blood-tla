---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x \in 0..2
Next == x' \in {x, (x + 1) % 5, 4}
Inv == PrintT(<<x>>)
====
