---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == [1..1 -> {n \in Nat : n < x}]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ~([i \in 1..1 |-> 1] \in S)
====
