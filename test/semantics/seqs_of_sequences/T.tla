---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<<<>>>>
Next == \/ x < 2 /\ x' = x + 1 /\ q' = [q EXCEPT ![1] = Append(@, x)]
        \/ Len(q) < 2 /\ x' = 0 /\ q' = Append(q, Head(q) \o <<x>>)
        \/ Len(q) = 2 /\ q[2] # q[1] /\ x' = Len(q[2]) /\ q' = <<q[2]>>
Small == Len(q[1]) < 4
====
