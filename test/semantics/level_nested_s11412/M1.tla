---- MODULE M1 ----
EXTENDS Integers
VARIABLES c, d
Ap(Op(_), v) == Op(v) + Op(1)
RECURSIVE Rec(_, _)
K(p) == INSTANCE M2 WITH c <- ((IF \E q5962 \in 0..2 : q5962 > (LET z2943 == p IN z2943 + z2943) THEN (p + p) ELSE (d + p)) * c), d <- (IF \E q7221 \in 0..2 : q7221 > ((LET l2803(a3, b3) == b3 IN l2803(c, d) + l2803(1, q7221)) - (q7221 * q7221)) THEN (LET l8092(a2, b2) == (a2 - b2) IN l8092(Ap(LAMBDA m3 : c, p), c) + l8092(1, (LET l6873(a3, b3) == b3 IN l6873(d, d) + l6873(1, 2)))) ELSE (LET l4542(a2, b2) == c IN l4542((d * d), p) + l4542(1, [f7553 \in 0..2 |-> d][2])))
X0(x0) == K(Ap(LAMBDA m2 : x0, x0))!O0(x0)
X1(x0, x1) == K(0)!O1(x0, x1)
X2(x0, x1) == K((IF \E q7692 \in 0..2 : q7692 > (x0 * 2) THEN [f8543 \in 0..2 |-> f8543][2] ELSE x0))!O2(x0, x1)
X3(x0) == K(d)!O9(x0)
Rec(n, y) == IF n <= 0 THEN ((LET l1992(a2, b2) == [f2843 \in 0..2 |-> c][2] IN l1992((LET z7363 == c IN z7363 + z7363), y) + l1992(1, d)) + ((LET z5633 == c IN z5633 + z5633) * Ap(LAMBDA m3 : y, d))) ELSE LET g(u) == d IN g(n) - Rec(n - 1, g(y) % 3)
O0(a, b) == (Ap(LAMBDA m0 : (c - (LET l4002(a2, b2) == (LET l5423(a3, b3) == a2 IN l5423(0, d) + l5423(1, c)) IN l4002(d, X3(0)) + l4002(1, (b - d)))), (c - Ap(LAMBDA m2 : d, [f5573 \in 0..2 |-> 2][0])))) % 11
O9(a) == Rec(a % 3, (1 - (IF \E q9613 \in 0..2 : q9613 > c THEN a ELSE d))) % 7
====
