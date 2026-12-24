---- MODULE T ----
\* Whether either fair action is possible could fail, and only the second one does, in a state without successors. So no
\* condition about a step fails there.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x = 0 /\ q = <<1>>
Next == \E n \in 1..3 : x # 8 /\ x < 12 /\ x' = x + n /\ q' = IF x' = 8 THEN <<>> ELSE <<n>>
One == x # 8 /\ Head(q) < 9 /\ x' = x + 1 /\ q' = <<1>>
Two == x # 7 /\ Head(q) < 9 /\ x' = x + 2 /\ q' = <<2>>
Spec == Init /\ [][Next]_vars /\ WF_vars(One) /\ WF_vars(Two)
Ends == <>(x > 10)
====
