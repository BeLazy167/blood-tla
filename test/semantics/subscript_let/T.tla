---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = 1 /\ y' = 1
Spec == Init /\ [][Next]_(LET a == y IN <<x, a>>)
Inv == TRUE
====
