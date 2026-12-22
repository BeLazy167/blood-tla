---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
RECURSIVE Add(_, _)
Add(n, m) == IF n <= 0 THEN m ELSE 1 + Add(n - 1, m)
Init == x = 0 /\ y = 0
Next == x' = (x + 1) % 4 /\ (y' = Add(x, x) \/ y' = Add(x, 40000 + x) \/ (y < 3 /\ y' = Add(x, 0 - 70000)))
Inv == y # 40007
====
