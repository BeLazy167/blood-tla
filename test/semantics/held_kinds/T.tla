---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets
VARIABLES x, v
Init == x = 0 /\ v = 1
Next == \/ x = 0 /\ x' = 1 /\ v' = "a"
        \/ x = 1 /\ v = "a" /\ x' = 2 /\ v' = <<v, 1>>
        \/ x = 2 /\ v[1] = "a" /\ v[2] = 1 /\ Len(v) = 2 /\ x' = 3 /\ v' = [n |-> v, s |-> {1, 2}]
        \/ x = 3 /\ v.n # <<>> /\ Cardinality(v.s) = 2 /\ x' = 4 /\ v' = TRUE
        \/ x = 4 /\ v /\ x' = 5 /\ v' = v
        \/ x = 5 /\ v = "a" /\ x' = 6 /\ v' = v
====
