---- MODULE M2 ----
EXTENDS Integers
VARIABLES c, d
Ap(Op(_), v) == Op(v) + Op(1)
RECURSIVE Rec(_, _)
K(p, q, s) == INSTANCE M3 WITH c <- (LET l7461(a1, b1) == (IF \E q4612 \in 0..2 : q4612 > s THEN d ELSE Ap(LAMBDA m3 : d, b1)) IN l7461([f7912 \in 0..2 |-> (LET l6833(a3, b3) == s IN l6833(d, p) + l6833(1, p))][0], (p - (LET l1323(a3, b3) == p IN l1323(d, c) + l1323(1, d)))) + l7461(1, ((q * s) * (LET l3853(a3, b3) == a3 IN l3853(q, 3) + l3853(1, q))))), d <- (LET l3761(a1, b1) == (LET l5392(a2, b2) == (p * b1) IN l5392((c + s), (LET z8213 == b1 IN z8213 + z8213)) + l5392(1, d)) IN l3761(c, [f2422 \in 0..2 |-> q][2]) + l3761(1, (s * c)))
X0(x0) == K((LET l8082(a2, b2) == (IF \E q9093 \in 0..2 : q9093 > d THEN x0 ELSE 2) IN l8082((LET l8003(a3, b3) == x0 IN l8003(d, d) + l8003(1, 1)), (LET l2123(a3, b3) == x0 IN l2123(3, c) + l2123(1, d))) + l8082(1, (LET z6853 == 0 IN z6853 + z6853))), Ap(LAMBDA m2 : (d + 1), Ap(LAMBDA m3 : x0, 2)), (LET l7142(a2, b2) == [f4153 \in 0..2 |-> x0][2] IN l7142(c, d) + l7142(1, x0)))!O0(x0)
X1(x0, x1) == K((LET l4452(a2, b2) == (x0 - 1) IN l4452(c, (LET l5823(a3, b3) == x0 IN l5823(d, x1) + l5823(1, x1))) + l4452(1, (LET l8443(a3, b3) == x1 IN l8443(x1, d) + l8443(1, d)))), Ap(LAMBDA m2 : (LET l6193(a3, b3) == x1 IN l6193(c, 3) + l6193(1, x0)), (LET l8703(a3, b3) == d IN l8703(c, c) + l8703(1, d))), d)!O1(x0, x1)
X2(x0) == K((LET l9992(a2, b2) == (LET l4713(a3, b3) == x0 IN l4713(b2, b2) + l4713(1, d)) IN l9992(1, (LET l1283(a3, b3) == c IN l1283(c, d) + l1283(1, 3))) + l9992(1, x0)), d, ((LET l8233(a3, b3) == a3 IN l8233(3, d) + l8233(1, x0)) - (x0 * 1)))!O2(x0)
X3(x0) == K((LET l6822(a2, b2) == (LET l7263(a3, b3) == 2 IN l7263(b2, d) + l7263(1, a2)) IN l6822((x0 * 1), (LET l6853(a3, b3) == d IN l6853(x0, c) + l6853(1, 2))) + l6822(1, Ap(LAMBDA m3 : x0, 0))), (LET l7502(a2, b2) == (LET l3483(a3, b3) == b3 IN l3483(a2, x0) + l3483(1, b2)) IN l7502(1, (LET l7013(a3, b3) == x0 IN l7013(3, 3) + l7013(1, c))) + l7502(1, d)), c)!O9(x0)
Rec(n, y) == IF n <= 0 THEN (IF \E q5771 \in 0..2 : q5771 > d THEN 2 ELSE X2(y)) ELSE LET g(u) == c IN g(n) - Rec(n - 1, g(y) % 3)
O0(p) == (X0((LET l6281(a1, b1) == 1 IN l6281(3, d) + l6281(1, (IF \E q6772 \in 0..2 : q6772 > [f4503 \in 0..2 |-> d][0] THEN 2 ELSE X3(p)))))) % 11
O1(q, a) == ([f9370 \in 0..2 |-> (LET z8381 == X0(a) IN z8381 + z8381)][0]) % 11
O2(a, b) == ((LET l6150(a0, b0) == a0 IN l6150(d, (X2(b) - [f6722 \in 0..2 |-> f6722][2])) + l6150(1, (b - b)))) % 11
O9(a) == Rec(a % 3, a) % 7
====
