---- MODULE T ----
EXTENDS Integers
VARIABLES x, g
Init == x = 0 /\ g = <<>>
Next == x < 3 /\ x' = x + 1 /\ g' = g
Same == g = <<>> /\ g = [i \in {} |-> 0] /\ DOMAIN g = {}
====
