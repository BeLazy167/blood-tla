---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
Init == x = 0 /\ y \in {"a", "b"}
Next == \/ x < 3 /\ x' = x + 1 /\ y' = IF y = "a" THEN "b" ELSE "a"
        \/ x = 3 /\ y = 1 /\ x' = 0 /\ y' = y
====
