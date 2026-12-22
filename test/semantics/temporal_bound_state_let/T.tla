---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == LET S == IF TRUE THEN 0..3 ELSE {x} IN \A i \in S : []<>(x = i)
====
