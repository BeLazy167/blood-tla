---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
T == x = 1 /\ <>(x = 0)
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == [](T ~> T)
====
