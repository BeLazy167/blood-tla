---- MODULE T ----
EXTENDS Integers
VARIABLES x, m
Init == x = 0 /\ m \in {[k |-> "a"], [k |-> "b", v |-> 1], [k |-> "b", v |-> 2]}
Next == \/ x < 2 /\ x' = x + 1 /\ m' = m
        \/ x = 2 /\ m.k = "b" /\ m.v = 2 /\ x' = 3 /\ m' = [k |-> "a"]
====
