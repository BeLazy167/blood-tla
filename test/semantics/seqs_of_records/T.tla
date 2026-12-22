---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<>>
Next == \/ x < 3 /\ Len(q) < 2 /\ x' = x + 1 /\ q' = Append(q, IF x = 1 THEN [t |-> "b"] ELSE [t |-> "a", n |-> x])
        \/ q # <<>> /\ Head(q).t = "a" /\ x' = Head(q).n /\ q' = Tail(q)
        \/ q # <<>> /\ Head(q).t = "b" /\ x' = 0 /\ q' = Tail(q)
====
