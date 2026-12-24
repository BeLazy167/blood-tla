---- MODULE M1 ----
EXTENDS Integers
VARIABLES c, d
Ap(Op(_), v) == Op(v) + Op(1)
RECURSIVE Rec(_, _)
K(p, q, s) == INSTANCE M2 WITH c <- ((IF \E q9732 \in 0..2 : q9732 > (LET l8453(a3, b3) == a3 IN l8453(c, q) + l8453(1, 0)) THEN (p - s) ELSE Ap(LAMBDA m3 : s, s)) * (LET l9812(a2, b2) == q IN l9812((LET l8143(a3, b3) == c IN l8143(s, d) + l8143(1, d)), (s + q)) + l9812(1, (LET l6413(a3, b3) == p IN l6413(d, s) + l6413(1, q))))), d <- Ap(LAMBDA m1 : (m1 * (q - 2)), (LET l8702(a2, b2) == b2 IN l8702((LET l5533(a3, b3) == 0 IN l5533(s, 3) + l5533(1, c)), (LET z6933 == p IN z6933 + z6933)) + l8702(1, (LET l6813(a3, b3) == 3 IN l6813(c, p) + l6813(1, d)))))
X0(x0, x1) == K([f1462 \in 0..2 |-> (LET l8603(a3, b3) == b3 IN l8603(f1462, x1) + l8603(1, x0))][0], x1, 2)!O0(x0, x1)
X1(x0, x1) == K((x0 + (x0 * x0)), ((2 * d) + 0), ((0 * x1) + (LET l4773(a3, b3) == d IN l4773(x0, x1) + l4773(1, 1))))!O1(x0, x1)
X2(x0) == K((LET l6212(a2, b2) == x0 IN l6212(0, 1) + l6212(1, (d + x0))), (c - (d + 3)), Ap(LAMBDA m2 : (LET l4273(a3, b3) == a3 IN l4273(c, m2) + l4273(1, x0)), (c - 2)))!O9(x0)
Rec(n, y) == IF n <= 0 THEN (LET l1571(a1, b1) == (LET l9252(a2, b2) == (a2 - c) IN l9252([f3983 \in 0..2 |-> b1][1], c) + l9252(1, (LET z3743 == c IN z3743 + z3743))) IN l1571(((d + c) - (c - 3)), ((2 * y) - X0(1, d))) + l1571(1, c)) ELSE LET g(u) == (LET l6902(a2, b2) == X2(d) IN l6902((d + y), X0(y, d)) + l6902(1, n)) IN g(n) - Rec(n - 1, g(y) % 3)
O0(a, b) == ((IF \E q3030 \in 0..2 : q3030 > X0(c, b) THEN X1((c + b), Ap(LAMBDA m2 : c, (b + c))) ELSE (LET l1091(a1, b1) == 2 IN l1091(((LET z2453 == a IN z2453 + z2453) + X0(b, c)), X2((LET z2343 == a IN z2343 + z2343))) + l1091(1, X0((d + a), X1(3, c)))))) % 11
O9(a) == Rec(a % 3, (LET z1922 == (LET l2713(a3, b3) == 0 IN l2713(d, a) + l2713(1, c)) IN z1922 + z1922)) % 7
====
