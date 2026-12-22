---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
vars == <<x, y>>
Init == x \in 0..11 /\ y \in 0..11
Right == x < 11 /\ x' = x + 1 /\ y' = y
Up == y < 11 /\ y' = y + 1 /\ x' = x
Home == x = 11 /\ y > 5 /\ x' = 0 /\ y' = y
Next == Right \/ Up \/ Home
Spec == Init /\ [][Next]_vars /\ WF_vars(Right) /\ WF_vars(Home)
P == <>(y = 11)
Q == <>(x = 11)
====
