---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = [c |-> 1, a |-> 0]
Next == r' = [c |-> IF r.a = 0 THEN {1} ELSE 1, a |-> 1 - r.a]
Spec == Init /\ [][Next]_r /\ WF_r(Next)
Prop == []<>(r.a = 0)
====
