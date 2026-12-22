---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
RECURSIVE Add(_, _)
Add(n, m) == IF n <= 0 THEN m ELSE Add(n - 1, m + 1)
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 4 /\ (y' = Add(x, 1) \/ y' = Add(x, 40000 + x) \/ (y < 3 /\ y' = Add(x, 0 - 70000)))
Inv == y # 40006
====
