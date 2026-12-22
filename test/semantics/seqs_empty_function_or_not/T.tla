---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<1>>
Next == \/ x < 1 /\ x' = x + 1 /\ q' = IF Len(q) = 1 THEN [i \in {} |-> 1] ELSE q
        \/ x = 0 /\ x' = 3 /\ q' = Tail(q)
        \/ x = 1 /\ x' = 2 /\ q' = [q EXCEPT !["a"] = 1]
====
