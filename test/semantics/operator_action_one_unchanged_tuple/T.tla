---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Go(k) == x' = k
RECURSIVE Rec(_)
Rec(k) == IF k = 0 THEN x' = 0 ELSE x' = k \/ Rec(k - 1)
Do(O(_), a) == O(a)
Init == x = 0
Next == Do(UNCHANGED, <<x>>) /\ x' \in 0..3
Inv == x < 2
====
