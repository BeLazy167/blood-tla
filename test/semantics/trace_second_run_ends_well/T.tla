---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == x' = x + 1 \/ x' = x
Inv == IF x = 2 THEN Head(<<>>) = 1 ELSE TRUE
====
