---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 2 /\ q = <<>>
Next == \/ x > 0 /\ x' = x - 1 /\ q' = Append(q, x)
        \/ Len(q) = 2 /\ q[x] = 7 /\ UNCHANGED <<x, q>>
====
