---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<1, 2, 3>>
Next == \/ x < 3 /\ x' = x + 1 /\ q' = SubSeq(q, 1, Len(q) - 1)
        \/ x < 3 /\ Len(q) < 4 /\ x' = x + 1 /\ q' = Append(q, x)
Inv == q # <<1>> \/ x > 1
====
