---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Init == x = 1
Next == /\ x < 3
        /\ x' = x + 1
        /\ \E s \in {{n \in Nat : n = x}} : (1 \in s)'
Inv == x # 2
====
