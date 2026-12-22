---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x = 0 /\ <<1>> # 1 /\ x' = 1
====
