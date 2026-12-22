---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<<<1>>>>
Next == \/ x < 2 /\ x' = x + 1 /\ q' = Append(q, [i \in {} |-> 1])
        \/ x = 2 /\ x' = 3 /\ q' = [q EXCEPT ![2]["a"] = 1]
====
