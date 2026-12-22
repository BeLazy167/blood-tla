---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
S == {n \in Nat : n < x} \X {0}
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == ~(<<1, 0>> \in S)
====
