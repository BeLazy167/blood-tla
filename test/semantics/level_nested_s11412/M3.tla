---- MODULE M3 ----
EXTENDS Integers
VARIABLES c, d
Ap(Op(_), v) == Op(v) + Op(1)
RECURSIVE Rec(_, _)
Rec(n, y) == IF n <= 0 THEN y ELSE LET g(u) == (IF \E q8602 \in 0..2 : q8602 > (q8602 + u) THEN n ELSE (IF \E q6353 \in 0..2 : q6353 > c THEN 1 ELSE 1)) IN g(n) - Rec(n - 1, g(y) % 3)
O0(a) == (Ap(LAMBDA m0 : c, (IF \E q9851 \in 0..2 : q9851 > a THEN Ap(LAMBDA m2 : 2, (LET z2493 == 0 IN z2493 + z2493)) ELSE 0))) % 11
O1(a, b) == (d) % 11
O2(a) == (((([f2063 \in 0..2 |-> f2063][1] + 2) + 1) - O0(O0(O0(0))))) % 11
O9(a) == Rec(a % 3, ((a * c) - c)) % 7
====
