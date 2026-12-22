---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = [a |-> 1, b |-> 0]
Next == r' = [a |-> IF r.b = 0 THEN {1} ELSE 1, b |-> 1 - r.b]
Spec == Init /\ [][Next]_r /\ WF_r(Next)
Prop == []<>(r.b = 0)
====
