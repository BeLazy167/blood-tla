---- MODULE T ----
\* TLC tests the invariant in every state, and each test writes. So it is never skipped, also when x stays.
EXTENDS Integers, TLC
VARIABLES x, y
F == {n \in Nat : PrintT(n) /\ n < 5}
Init == x = 0 /\ y = 0
Next == (x' = x /\ y' = 1 - y) \/ (x' = 1 - x /\ y' = y)
Inv == x \in F
====
