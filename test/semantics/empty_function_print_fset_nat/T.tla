---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, n
Init == x = [{} -> Nat] /\ n = 0
Next == n < 2 /\ n' = n + 1 /\ x' = x
Inv == PrintT(<<[{} -> Nat]>>) /\ PrintT(<<x>>)
====
