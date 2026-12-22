---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<1>>
Next == \/ q # <<>> /\ x < 3 /\ x' = x + Head(q) /\ q' = Tail(q)
        \/ x < 3 /\ x' = x + 1 /\ q' = Append(q, 2)
        \/ x = 1 /\ x' = 3 + Head(q) /\ q' = q
====
