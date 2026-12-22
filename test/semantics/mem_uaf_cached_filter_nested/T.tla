---- MODULE T ----
EXTENDS Integers
VARIABLE x
S == {n \in {k \in Nat : k > 0} : n < 10}
Dummy(a, b, c, d, e, f) == a + b + c + d + e + f
Init == x = 1 /\ 1 \in S
Next == x' = IF x < 4 THEN x + 1 ELSE 1
Inv == Dummy(1, 2, 3, 4, 5, 6) = 21 /\ x \in S
====
