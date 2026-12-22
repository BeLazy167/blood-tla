---- MODULE T ----
EXTENDS Integers
VARIABLES x, g
Init == x = 0 /\ g = <<>>
Next == \/ x < 3 /\ x' = x + 1 /\ g' \in [{} -> {1, 2}]
        \/ x = 3 /\ g' = [g EXCEPT !["a"] = 1] /\ x' = 4
        \/ x = 1 /\ (\E h \in [{} -> {1}] : g' = h) /\ x' = 3
====
