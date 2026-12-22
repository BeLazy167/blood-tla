---- MODULE T ----
EXTENDS Integers
VARIABLES x, y, f
Init == x = 0 /\ y = 0 /\ f = [i \in 1..3 |-> 0]
Next == /\ x' = (x + 1) % 6
        /\ y' = IF x \in DOMAIN f THEN f[x] + x ELSE 7
        /\ f' = f
Low == (CASE x = 0 -> 0 [] x < 4 -> f[x] [] OTHER -> 1) < 2
====
