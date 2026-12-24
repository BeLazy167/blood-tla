---- MODULE T ----
\* The condition of the property fails only for one step: the third of a state in the middle of a level. The state before it has no
\* successors, so a source without entries lies between two that have some.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x \in 0..3 /\ q = <<>>
Step(n) == x # 2 /\ x < 40 /\ x' = x + 4 * n /\ q' = IF x = 7 /\ n = 3 THEN <<>> ELSE <<n>>
Next == \E n \in 1..3 : Step(n)
Good == x' > x /\ (x = 7 => Head(q') < 9)
Spec == Init /\ [][Next]_vars
Ends == []<><<Good>>_vars
====
