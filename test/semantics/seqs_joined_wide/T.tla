---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q, p
Init == x = 0 /\ q = <<1000>> /\ p = <<>>
Next == \/ x < 3 /\ x' = x + 1 /\ q' = Append(q, 900 + x) /\ p' = q \o q
        \/ x = 3 /\ x' = 4 /\ q' = q /\ p' = Tail(p) \o <<1>>
        \/ x = 4 /\ p[Len(q)] = 902 /\ x' = 5 /\ q' = SubSeq(p, x - 2, Len(p) - 1) /\ p' = [p EXCEPT ![x] = 7]
====
