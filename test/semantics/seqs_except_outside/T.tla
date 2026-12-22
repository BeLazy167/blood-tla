---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<7>>
Next == \/ x < 4 /\ x' = x + 1 /\ q' = [q EXCEPT ![x] = x]
        \/ Len(q) < 3 /\ x' = 0 /\ q' = Append(q, 5)
====
