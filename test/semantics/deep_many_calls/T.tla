---- MODULE T ----
EXTENDS Integers
VARIABLES n, r
RECURSIVE Fib(_)
Fib(k) == IF k < 2 THEN k ELSE Fib(k - 1) + Fib(k - 2)
Init == n = 12 /\ r = 0
Next == n < 17 /\ n' = n + 1 /\ r' = Fib(n')
Inv == r < 1597
====
