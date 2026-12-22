---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 1 /\ q = <<1>>
Next == \/ x < 4 /\ x' = x + 1 /\ q' = IF x < 3 THEN Append(q, x) ELSE Tail(q)
        \/ x > 3 /\ q[x - 1] = 2 /\ UNCHANGED <<x, q>>
====
