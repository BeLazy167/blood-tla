---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
f == [i \in 1..2 |-> TRUE]
Next == x' = 0 /\ y' = 0
Inv == x = 0 \/ f[99]
Init == x = 0 /\ y = 0
====
