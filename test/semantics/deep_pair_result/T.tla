---- MODULE T ----
EXTENDS Integers
VARIABLES x, y
RECURSIVE Both(_)
Both(n) == IF n <= 0 THEN [lo |-> 1, hi |-> 2] ELSE LET p == Both(n - 1) IN [lo |-> p.hi, hi |-> p.lo + p.hi]
Init == x = 0 /\ y = [lo |-> 0, hi |-> 0]
Next == x' = (x + 1) % 6 /\ y' = Both(x)
Inv == y.hi - y.lo # 3
====
