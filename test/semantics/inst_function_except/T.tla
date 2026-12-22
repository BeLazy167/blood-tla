---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y = 0
StepX == x' = 1 - x /\ y' = y
StepY == y' = (y + 1) % 3 /\ x' = x
Next == StepX \/ StepY
vars == <<x, y>>
Spec == Init /\ [][Next]_vars /\ WF_vars(StepX) /\ WF_vars(StepY)
A == INSTANCE Abs WITH f <- [i \in 1..2 |-> IF i = 1 THEN x ELSE y % 2]
Prop == A!P
====
