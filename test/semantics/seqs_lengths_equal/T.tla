---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q, p
Init == x = 0 /\ q = <<>> /\ p = <<"a", "b">>
Next == \/ x < 2 /\ x' = x + 1 /\ q' = Append(q, x) /\ p' = Append(Tail(p), "a")
        \/ x > 0 /\ q = p /\ x' = 0 /\ UNCHANGED <<q, p>>
====
