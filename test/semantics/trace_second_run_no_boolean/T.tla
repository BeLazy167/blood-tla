---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == x' = x + 1 \/ (x = 1 /\ "a" /\ x' = 3)
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
