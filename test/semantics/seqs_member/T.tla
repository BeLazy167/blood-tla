---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == \/ x < 3 /\ Len(q) < 3 /\ x' = x + 1 /\ q' = Append(q, (x + 1) % 3)
        \/ x < 3 /\ Len(q) < 3 /\ x' = x + 1 /\ q' = Append(q, 1)
        \/ x = 3 /\ q \in Seq({1, 2}) /\ x' = 4 /\ q' = <<>>
        \/ x = 3 /\ q \in {<<1, 2, 0>>, <<1, 1>>} /\ x' = 5 /\ q' = <<>>
====
