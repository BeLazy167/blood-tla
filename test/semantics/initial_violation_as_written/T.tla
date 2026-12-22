---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, z
Init == x \in 0..9 /\ y = 1..3 /\ z = [i \in 1..2 |-> 0..i]
Next == UNCHANGED <<x, y, z>>
Inv == x # 6
====
