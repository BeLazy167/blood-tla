---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE x
Half == INSTANCE Counter WITH n <- x \div 2, Max <- 2
Init == x = 0
Next == x < 5 /\ x' = x + 1
Spec == Init /\ [][Next]_x
Refines == Half!Behave
====
