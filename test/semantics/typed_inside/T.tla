---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS m, n, k, u
VARIABLE x
Init == x = 0
Next == x < 2 /\ x' = (IF <<1, m>> = <<1, n>> THEN 1 ELSE 2)
Inv == x < 2 \/ PrintT("reached")
====
