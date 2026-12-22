---- MODULE T ----
EXTENDS Integers
VARIABLE x
F == [a \in {k \in Nat : k > 0}, b \in {k \in Nat : k > 0} |-> a + b]
Dummy(a, b, c, d, e, f) == a + b + c + d + e + f
Init == x = 1 /\ F[1, 1] = 2
Next == x' = IF x < 4 THEN x + 1 ELSE 1
Inv == Dummy(1, 2, 3, 4, 5, 6) = 21 /\ F[x, x] = x + x
====
