---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q, p
Init == x = 0 /\ q = <<"a">> /\ p = <<>>
Next == \/ x < 3 /\ x' = x + 1 /\ q' = q /\ p' = Append(p, IF x = 2 THEN "c" ELSE "b")
        \/ Len(p) > 1 /\ x' = 0 /\ q' = Tail(p) /\ p' = <<>>
Inv == q \in Seq({"a", "b"})
====
