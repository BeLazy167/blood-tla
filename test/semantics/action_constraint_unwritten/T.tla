---- MODULE T ----
EXTENDS Integers, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == \/ y = 0 /\ x = 0 /\ x' = 1 /\ y' = 0
        \/ x = 1 /\ x' = 1 /\ y' = 1
C == x = 0
Inv == y # 1
====
