---- MODULE T ----
\* TLC looks at {2} first and finds it, so the empty set of the CHOOSE for {0, 1} is no error. In the last step it is.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{0, 1}, {2}, {3, 4, 5}} /\ x = 0
P == 0..8
Next == x < 2 /\ x' = x + 1 /\ Z' = IF \E p \in Z \cup {{8, x}} : (CHOOSE q \in p : q >= 2 * (x + 1)) >= 2 THEN Z ELSE {}
====
