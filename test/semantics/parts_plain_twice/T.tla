---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
R(p) == [](p)
Q(p) == R(p)
Prop == Q(x = 0)
====
