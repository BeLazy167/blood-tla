---- MODULE T ----
\* The condition fails for the first successor of one state only, and it reads the state before the step as well.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x \in 5..8 /\ q = <<1>>
Next == \E n \in 1..3 : x < 40 /\ x' = x + 4 * n /\ q' = IF x = 7 /\ n = 1 THEN <<>> ELSE <<n>>
Good == x' > x /\ (x = 7 => Head(q') < 9)
Spec == Init /\ [][Next]_vars
Ends == []<><<Good>>_vars
====
