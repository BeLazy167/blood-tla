---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Turn == x' = (x + 1) % 3 /\ y' = y
Stop == x = 1 /\ y' = 1 /\ x' = x
Next == Turn \/ Stop
vars == <<x, y>>
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
P == (x = 0) ~> (y = 1)
====
