---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == (x' = 1 \/ (PrintT(<<1>>) /\ x' = 2)) /\ y' = y
Inv == x # 1
Al == [z |-> x]
====
