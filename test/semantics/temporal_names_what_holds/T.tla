---- MODULE T ----
EXTENDS Integers
VARIABLE x
Next == (x < 3 /\ x' = x + 1) \/ (x = 3 /\ x' = 1)
Spec == x = 0 /\ [][Next]_x /\ WF_x(Next)
Broken == <>[](x = 1)
Holds == <>[](x < 9)
====
