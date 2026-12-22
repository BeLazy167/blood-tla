---- MODULE T ----
EXTENDS Integers
VARIABLES x, g
Init == x = 0 /\ g = <<>>
Next == \/ x < 3 /\ x' = x + 1 /\ g' = g
        \/ x = 2 /\ g' = [g EXCEPT !["a"] = 1] /\ x' = 9
====
