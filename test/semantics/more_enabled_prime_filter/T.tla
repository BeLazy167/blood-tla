---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == {n \in Nat : n = x}
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ENABLED (x' = 2 /\ 2 \in S') /\ x # 3
====
