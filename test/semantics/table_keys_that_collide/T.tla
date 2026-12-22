---- MODULE T ----
EXTENDS Integers, FiniteSets, TLC
VARIABLES a, b, c, n, z
\* Each of the three sets is one word of the key. With them {}, {}, {} and {}, {0}, Other the hashes of both keys are equal
Other == {2, 3, 5, 7, 8, 10, 16, 18, 19, 20, 21, 22, 24, 29, 30, 31, 32, 35, 36, 37, 39, 40, 43, 44, 45, 46, 48, 49, 50, 52, 53, 57, 58, 59, 60, 63}
All == (1 :> Cardinality(a)) @@ (2 :> Cardinality(b)) @@ (3 :> Cardinality(c))
Init == a = {} /\ b = {} /\ c = {} /\ n = 0 /\ z = (1 :> 0)
Next == \/ n = 0 /\ n' = 1 /\ z' = All /\ a' = {} /\ b' = {0} /\ c' = Other
        \/ n = 1 /\ n' = 2 /\ z' = All /\ a' = 0..63 /\ b' = 0..63 /\ c' = 0..63
Inv == n = 2 => z[2] = 0
====
