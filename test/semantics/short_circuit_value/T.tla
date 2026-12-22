---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
f == [i \in 1..2 |-> TRUE]
Next == x' = (IF x = 0 \/ f[99] THEN 0 ELSE 1) /\ y' = 0
Init == x = 0 /\ y = 0
====
