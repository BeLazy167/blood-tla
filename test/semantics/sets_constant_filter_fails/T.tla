---- MODULE T ----
\* The filter fails only for a number that x never is.
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
F == {n \in Nat : 6 \div (2 - n) > 0}
Inv == x \in F /\ y \in F
Next == (x' = x /\ y' = 1 - y) \/ (x' = 1 - x /\ y' = y)
====
