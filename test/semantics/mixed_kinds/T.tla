---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_vars /\ WF_vars(Next)
P1 == [](x < 3)
P2 == [][x' # x]_x
P3 == (x = 0) ~> (x = 1)
P4 == <>[](x < 3)
P5 == x = 0
====
