---- MODULE T ----
EXTENDS Integers
VARIABLE x
F == [n \in {k \in Nat : k > 0} |-> n + 1]
Dummy(a, b, c, d, e, f) == a + b + c + d + e + f
Init == x = 0 /\ F[1] = 2
Next == x' = IF x < 3 THEN x + 1 ELSE 0
Inv == Dummy(1, 2, 3, 4, 5, 6) = 21 /\ F[x + 1] = x + 2
====
