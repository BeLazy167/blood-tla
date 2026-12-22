---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == \/ Len(q) < 3 /\ x' = x /\ q' = Append(q, x)
        \/ x < 2 /\ x' = x + 1 /\ q' = q
        \/ q' = Append(q, 9) /\ x' = 0 /\ Len(q') < 1
====
