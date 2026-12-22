---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Do(O(_), a) == O(a)
I == INSTANCE Part
Init == x = 0
Next == x < 3 /\ x' = x + 1 /\ (I!Dp(', x)) = x + 1
Inv == x < 2
====
