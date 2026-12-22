---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q, p
Init == x = 0 /\ q = <<"b">> /\ p = <<"c">>
Next == \/ x < 2 /\ Len(q) < 3 /\ x' = x + 1 /\ q' = Append(q, "a") /\ p' = Append(p, IF x = 0 THEN "b" ELSE "c")
        \/ x < 2 /\ Len(p) < 3 /\ x' = x + 1 /\ q' = Append(q, "b") /\ p' = <<"b">>
        \/ x = 1 /\ p = q /\ x' = 7 /\ UNCHANGED <<q, p>>
        \/ x = 2 /\ q # p /\ x' = 3 /\ q' = p /\ UNCHANGED p
        \/ x = 3 /\ q = p /\ x' = 4 /\ q' = <<"a">> \o p /\ p' = Tail(q)
====
