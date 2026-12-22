---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
A == x' = IF x < 2 THEN x + 1 ELSE x
Next == A /\ y' = 1 - y
I == ENABLED <<A>>_x
Spec == Init /\ [][Next]_<<x, y>>
====
