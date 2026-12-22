---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLE x
Init == x = 0
Next == x < 100 /\ x' \in (x + 1)..(x + 40)
Inv == x # 131
====
