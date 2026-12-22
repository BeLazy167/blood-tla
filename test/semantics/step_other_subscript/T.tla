---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == (x' = (x + 1) % 3 /\ y' = y) \/ (y' = 1 - y /\ x' = x)
Spec == Init /\ [][Next]_<<x, y>>
P == [][x' > x \/ x' = 0]_x
Q == [][x' > x \/ x' = 0]_y
====
