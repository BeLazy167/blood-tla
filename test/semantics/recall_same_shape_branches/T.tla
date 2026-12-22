---- MODULE T ----
EXTENDS Integers, TLC, FiniteSets
VARIABLES a, b, c, z
Op == (1 :> (a + 5 * b + 25 * c)) @@ (2 :> (a' + 5 * b' + 25 * c'))
Init == a = 0 /\ b = 1 /\ c = 2 /\ z = (1 :> 0)
Next == \/ a' = (a + 1) % 4 /\ b' = b /\ c' = c /\ z' = Op
        \/ a' = a /\ b' = (b + 1) % 4 /\ c' = c /\ z' = Op
        \/ a' = a /\ b' = b /\ c' = (c + 1) % 4 /\ z' = Op
        \/ a' = b /\ b' = a /\ c' = c /\ z' = Op
Inv == Cardinality({1}) = 1 /\ (z[1] = 0 \/ z[2] = a + 5 * b + 25 * c)
====
