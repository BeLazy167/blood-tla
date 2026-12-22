---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = [t |-> 1] /\ y = 0
Next == \/ y < 2 /\ y' = y + 1 /\ x' = x
        \/ y = 2 /\ y' = 3 /\ x' \in {[t |-> 2], [q |-> "a"]}
        \/ y = 3 /\ x' = x /\ y' = IF x \in [q : 1..2] THEN 4 ELSE 5
Inv == y < 9
====
