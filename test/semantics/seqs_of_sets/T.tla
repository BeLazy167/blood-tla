---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<{0}>>
Next == \/ x \in {0, 2} /\ x' = x + 1 /\ q' = Append(q, {x})
        \/ x = 1 /\ x' = 2 /\ q' = Append(q, 0..1)
        \/ x = 3 /\ q[3] = {0, 1} /\ q[2] = {0} /\ x' = 4 /\ q' = [q EXCEPT ![2] = @ \cup {2}]
        \/ x = 4 /\ q[2] = {0, 2} /\ x' = 5 /\ q' = <<>>
====
