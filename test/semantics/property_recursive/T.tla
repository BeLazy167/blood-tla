---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == x' = (x + 1) % 3
vars == x
Spec == Init /\ [][Next]_x /\ WF_x(Next)
RECURSIVE Reach(_)
Reach(n) == IF n = 0 THEN <>(x = 0) ELSE <>(x = n) /\ Reach(n - 1)
Prop == Reach(2)
====
