---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Do(O(_), a) == O(a)

Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ (LET Dl(O(_), a) == O(a) IN Dl(', x)) = x + 1
Inv == x < 2
====
