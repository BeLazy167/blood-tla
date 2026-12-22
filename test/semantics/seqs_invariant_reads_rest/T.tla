---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q, r, y
Init == q = <<"a">> /\ r = "c" /\ y = 0
Next == \/ y' = (y + 1) % 3 /\ UNCHANGED <<q, r>>
        \/ y = 2 /\ y' = 0 /\ q' = Append(Tail(q), "b") /\ r' = r
Inv == Append(q, r) = <<"b", "b">> \/ y < 2
====
