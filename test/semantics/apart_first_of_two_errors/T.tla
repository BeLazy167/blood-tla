---- MODULE T ----
\* Both conditions fail, the first one for a later step of the same level than the second one. The search ends at the earlier step.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x = 0 /\ q = <<1>>
Next == \E n \in 1..6 : x < 40 /\ x' = 7 * x + n /\ q' = IF x = 2 /\ n = 3 THEN <<>> ELSE IF x = 5 /\ n = 2 THEN <<0>> ELSE <<n>>
One == x' > x /\ 5 \div Head(IF q' = <<>> THEN <<1>> ELSE q') >= 0
Two == x' > x /\ Head(q') >= 0
Spec == Init /\ [][Next]_vars
Ends == []<><<One>>_vars /\ []<><<Two>>_vars
====
