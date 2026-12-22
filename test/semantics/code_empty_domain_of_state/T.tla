---- MODULE T ----
EXTENDS Integers
VARIABLES x, S, g
Init == x = 0 /\ S = {1, 2} /\ g = [i \in {1, 2} |-> 0]
Next == \/ S # {} /\ S' = S \ {x + 1} /\ x' = x + 1 /\ g' = [i \in S' |-> x]
        \/ x = 2 /\ x' = 3 /\ S' = S /\ g' = [g EXCEPT !["a"] = 1]
====
