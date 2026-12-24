---- MODULE T ----
\* In one state the first successor makes the condition of the property fail, and the last one breaks the invariant. TLC works out
\* the condition when all successors are there, so the invariant comes first.
EXTENDS Naturals, Sequences
VARIABLES x, q
vars == <<x, q>>
Init == x = 0 /\ q = <<1>>
Next == \E n \in 1..3 : x < 20 /\ x' = x + n /\ q' = IF x = 5 /\ n = 1 THEN <<>> ELSE <<n>>
Good == x' > x /\ Head(q') > 0
Spec == Init /\ [][Next]_vars
Inv == ~(x = 8 /\ q = <<3>>)
Ends == []<><<Good>>_vars
====
