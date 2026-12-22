---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == \/ x < 3 /\ x' = x + 1 /\ q' = Append(q, x)
        \/ q # <<>> /\ x' = Head(q) /\ q' = Tail(q)
        \/ Len(q) > 1 /\ x' = q[2] /\ q' = [q EXCEPT ![2] = 0]
        \/ x \in DOMAIN q /\ x' = q[x] /\ q' = SubSeq(q, x, Len(q))
        \/ \E i \in 1..Len(q) : x' = q[i] /\ q' = q
Few == Len(q) < 4
====
