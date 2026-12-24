---- MODULE T ----
\* Two conditions about a step. Only the second one fails, for one step.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x = 0 /\ q = <<1>>
Next == \E n \in 1..3 : x < 12 /\ x' = x + n /\ q' = IF x = 7 /\ n = 2 THEN <<>> ELSE <<n>>
One == x' > x /\ (x > 50 => Head(q') = 1)
Two == x' > x /\ Head(q') > 0
Spec == Init /\ [][Next]_vars
Ends == []<><<One>>_vars /\ []<><<Two>>_vars
====
