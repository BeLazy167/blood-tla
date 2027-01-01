---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = "a" \/ x' = 1 \/ x' = Head(<<>>))
Inv == x \in {0, "a"}
====
