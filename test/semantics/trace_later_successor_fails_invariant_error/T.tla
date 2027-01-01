---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == TRUE /\ (x' = x + 1 \/ (x = 1 /\ x' = Head(<<>>)))
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
