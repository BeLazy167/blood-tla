---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 4
Yes == 1 = 1 \/ x = 0
Or(p, q) == p \/ q
One(p) == 1 = 1
Spec == Init /\ [][Next]_x /\ WF_x(Next)
Prop == IF ~(LET F(p) == 1 = 1 \/ p = 0 IN F(x)) THEN []<>(x = 2) ELSE []<>(x = 7)
====
