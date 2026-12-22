---- MODULE T ----
EXTENDS Integers, TLC, Sequences
VARIABLE x
Init == x = 0
Next == x' = x + 1
C == x < 1
I == x = 0 \/ <<5>>[x + 1] = 5
Spec == Init /\ [][Next]_x
====
