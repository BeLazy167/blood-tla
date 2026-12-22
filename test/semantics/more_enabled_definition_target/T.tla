---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
P == x'
Init == x = 1
Next == x < 3 /\ P = x + 1
Inv == ENABLED (P \in {5}) /\ x # 3
====
