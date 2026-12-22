---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<7>>
Next == \/ x < 2 /\ x' = x + 1 /\ q' = Append(q, x)
        \/ x = 2 /\ x' = 3 /\ q' = [q EXCEPT !["a"] = 1]
====
