---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == (x' = 1 \div 0 \/ x' = 1) /\ y' = y
Inv == x # 1
====
