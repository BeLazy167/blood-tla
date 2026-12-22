---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = [p |-> [a |-> 1, b |-> 0]]
Next == r' = [p |-> [a |-> IF r.p.b = 0 THEN {1} ELSE 1, b |-> 1 - r.p.b]]
Spec == Init /\ [][Next]_r /\ WF_r(Next)
Prop == []<>(r.p.b = 0)
====
