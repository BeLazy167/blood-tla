---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, v
Init == x = 0 /\ v = 7
Next == \/ x = 0 /\ x' = 1 /\ v' = <<x, "a">>
        \/ x = 1 /\ x' = 2 /\ v' = <<x, {x, 7}, v>>
        \/ x = 2 /\ x' = 3 /\ v' = <<x, [i \in 1..2 |-> 1 \div (i - x)]>>
====
