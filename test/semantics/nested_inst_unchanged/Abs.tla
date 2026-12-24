---- MODULE Abs ----
EXTENDS Integers
VARIABLE x
Init == (x = 0) \/ (x = 1)
L(p) == INSTANCE Low WITH c <- (IF x = p THEN 1 ELSE x % 2)
N == (x = 1 /\ x' = (x + 2) % 3) \/ (x = 1 /\ x' = 1)
M == (x = 1 /\ x' = 0) \/ (x = 1 /\ x' = 1)
Joint == M /\ L(0)!Next
Next == N \/ M
F0 == Init /\ [][Next]_x /\ WF_x(Joint)
====
