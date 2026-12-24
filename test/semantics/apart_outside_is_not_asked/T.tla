---- MODULE T ----
\* The condition would fail for a step to a state outside the constraint, which TLC does not put into the graph.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x = 0 /\ q = <<1>>
Next == \E n \in 1..3 : x' = x + n /\ q' = IF x' > 9 THEN <<>> ELSE <<n>>
Good == x' > x /\ Head(q') > 0
Spec == Init /\ [][Next]_vars
Small == x <= 9
Ends == []<><<Good>>_vars
====
