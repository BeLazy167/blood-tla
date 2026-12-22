---- MODULE T ----
EXTENDS Integers
VARIABLE r
Init == r = [i \in {1, 2} |-> 1]
Next == r' = [i \in {1, 2} |-> IF r[2] = 1 THEN (IF i = 1 THEN {1} ELSE 2) ELSE 1]
Spec == Init /\ [][Next]_r /\ WF_r(Next)
Prop == []<>(r[2] = 1)
====
