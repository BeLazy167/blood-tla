---- MODULE T ----
EXTENDS Integers
VARIABLE x
F == [n \in {k \in Int : k >= 0} |-> n * 2]
Init == x = 0 /\ 1 \in DOMAIN F
Next == LET a == x + 1
            b == a + 1
            c == b + 1
        IN x' = IF x < 5 THEN x + 1 ELSE 0 /\ c > 0
Inv == F[x] = x * 2
====
