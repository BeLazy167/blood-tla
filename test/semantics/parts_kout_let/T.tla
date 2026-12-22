---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
P == LET z == 1 = 2 IN z /\ [](x \in 0..5)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == P
====
