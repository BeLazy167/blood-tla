---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Do(O(_), a) == O(a)
Du(O(_), a) == Do(O, a)
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ (Du(', x)) = x + 1
Inv == x < 2
====
