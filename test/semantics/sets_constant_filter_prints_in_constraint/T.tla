---- MODULE T ----
\* The constraint writes for every state that is made, also when it only reads what stays.
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
F == {n \in Nat : PrintT(<<"tested", n>>) /\ n < 5}
Small == x \in F
Next == (x' = x /\ y' = 1 - y) \/ (x' = 1 - x /\ y' = y)
====
