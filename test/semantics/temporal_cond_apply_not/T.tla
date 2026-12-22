---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Yes == 1 = 1 \/ x = 0
Or(p, q) == p \/ q
One(p) == 1 = 1
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == IF ~([i \in {1, 2} |-> IF i = 1 THEN TRUE ELSE x = 0][1]) THEN []<>(x = 2) ELSE []<>(x = 7)
====
