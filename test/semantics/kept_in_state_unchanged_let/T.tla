---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 1 /\ y = 0
Next == LET a == <<x, y>> IN \E i \in {1, 2} : (x' = i /\ y' = y /\ a' # <<9, 9>>) /\ (ENABLED (a[1] = i /\ UNCHANGED a))'
Inv == x = 1
====
