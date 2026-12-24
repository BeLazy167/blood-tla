---- MODULE T ----
EXTENDS Integers, Sequences, TLC
CONSTANT A_t
VARIABLE x
Init == x = 0
Next == x' = IF A_t \in 1..0 THEN 1 ELSE 2
====
