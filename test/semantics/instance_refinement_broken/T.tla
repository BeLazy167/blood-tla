---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Copy == INSTANCE Counter WITH n <- x, Max <- 5
Init == x = 0
Next == x < 5 /\ x' = x + (IF x = 2 THEN 2 ELSE 1)
Spec == Init /\ [][Next]_x
Refines == Copy!Behave
====
