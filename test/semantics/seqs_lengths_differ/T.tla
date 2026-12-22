---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q, p
Init == x = 0 /\ q = <<>> /\ p = <<"a", "b">>
Next == x < 1 /\ x' = x + 1 /\ q' = Append(q, x) /\ p' = Append(p, "a")
Inv == q # p
====
