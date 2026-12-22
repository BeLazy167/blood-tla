---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<<<1>>>>
Next == \/ x < 2 /\ x' = x + 1 /\ q' = Append(q, <<>>)
        \/ x = 2 /\ q[2] = <<>> /\ x' = 3 /\ q' = [q EXCEPT ![2] = Append(@, 1)]
====
