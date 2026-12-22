---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == \/ x < 2 /\ Len(q) < 2 /\ x' = x + 1 /\ q' = Append(q, IF x = 1 THEN [t |-> "b"] ELSE [t |-> "a", n |-> x])
        \/ x = 2 /\ x' = Head(q).n + 3 /\ q' = Tail(q)
        \/ x = 3 /\ x' = Head(q).n /\ q' = Tail(q)
====
