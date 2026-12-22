---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = 1
Next == r' = {1}
Spec == Init /\ [][Next]_r /\ WF_r(Next)
Prop == []<>(r = 1)
====
