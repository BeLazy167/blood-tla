---- MODULE T ----
\* A predicate of the tableau fails in a state that a step leads to. The state before it is fine.
EXTENDS Naturals, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<1, 2>>
Next == \/ x < 9 /\ x' = x + 1 /\ q' = IF x = 6 THEN <<>> ELSE <<x, x + 1>>
        \/ x < 9 /\ x' = x + 2 /\ q' = <<x>>
Spec == Init /\ [][Next]_<<x, q>> /\ WF_<<x, q>>(Next)
Leads == [](x = 3 => <>(Head(q) > 100))
====
