---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
Ap(Op(_), v) == Op(v) + Op(1)
I(p, q) == INSTANCE M1 WITH c <- (LET l7801(a1, b1) == ((LET z7303 == x IN z7303 + z7303) * q) IN l7801((LET l9282(a2, b2) == (LET l6973(a3, b3) == b3 IN l6973(0, y) + l6973(1, x)) IN l9282((LET z7593 == q IN z7593 + z7593), p) + l9282(1, (p - q))), q) + l7801(1, y)), d <- (LET l3601(a1, b1) == (LET z4342 == (a1 - y) IN z4342 + z4342) IN l3601((LET z9002 == p IN z9002 + z9002), Ap(LAMBDA m2 : 2, [f4043 \in 0..2 |-> p][0])) + l3601(1, y))
Init == x = 0 /\ y = 1
Next == \E k \in 0..2 : x' = I(((LET z9443 == y IN z9443 + z9443) + (LET l3573(a3, b3) == a3 IN l3573(k, 0) + l3573(1, k))), y)!O9((LET l4492(a2, b2) == (LET l8773(a3, b3) == a2 IN l8773(1, b2) + l8773(1, a2)) IN l4492((IF \E q5113 \in 0..2 : q5113 > y THEN 2 ELSE x), x) + l4492(1, Ap(LAMBDA m3 : m3, x)))) % 5 /\ y' = I([f7682 \in 0..2 |-> Ap(LAMBDA m3 : k, f7682)][1], (LET l4652(a2, b2) == (LET l8223(a3, b3) == a2 IN l8223(b2, b2) + l8223(1, y)) IN l4652(x, (LET l5413(a3, b3) == a3 IN l5413(2, 0) + l5413(1, x))) + l4652(1, Ap(LAMBDA m3 : 3, y))))!O9((LET l8622(a2, b2) == (LET z4703 == k IN z4703 + z4703) IN l8622((LET l7483(a3, b3) == y IN l7483(x, y) + l7483(1, k)), 3) + l8622(1, (LET l3953(a3, b3) == k IN l3953(y, y) + l3953(1, y))))) % 3
Spec == Init /\ [][Next]_<<x, y>>
P1 == PrintT(<<x, y, I(y, y)!O9((IF \E q8082 \in 0..2 : q8082 > (LET l8603(a3, b3) == q8082 IN l8603(x, x) + l8603(1, y)) THEN (IF \E q2443 \in 0..2 : q2443 > 3 THEN x ELSE 1) ELSE y)), I(2, (LET l9242(a2, b2) == (IF \E q9133 \in 0..2 : q9133 > q9133 THEN b2 ELSE 2) IN l9242([f4783 \in 0..2 |-> f4783][1], (2 - x)) + l9242(1, (LET l5863(a3, b3) == a3 IN l5863(x, y) + l5863(1, y)))))!O9((LET l9952(a2, b2) == y IN l9952([f2443 \in 0..2 |-> 0][0], Ap(LAMBDA m3 : 3, 1)) + l9952(1, (LET l4133(a3, b3) == x IN l4133(3, y) + l4133(1, 1)))))>>)
P2 == \A p \in 0..1 : I((IF \E q9382 \in 0..2 : q9382 > (IF \E q2363 \in 0..2 : q2363 > q9382 THEN q9382 ELSE q9382) THEN (LET l5053(a3, b3) == p IN l5053(p, p) + l5053(1, y)) ELSE (0 - 1)), (IF \E q5162 \in 0..2 : q5162 > x THEN y ELSE (0 - y)))!O9(x) # 12
Con == x \in -9..9 /\ I(x, ((0 * y) - Ap(LAMBDA m3 : m3, x)))!O0((LET l2762(a2, b2) == (IF \E q8203 \in 0..2 : q8203 > q8203 THEN b2 ELSE y) IN l2762([f7463 \in 0..2 |-> 0][0], 0) + l2762(1, 3)), y) # 13
V == <<x, y, I(x, ((IF \E q4033 \in 0..2 : q4033 > x THEN y ELSE y) - (LET l2163(a3, b3) == x IN l2163(3, 2) + l2163(1, x))))!O0(0, (LET z3772 == y IN z3772 + z3772))>>
Pr == [][I((LET l1622(a2, b2) == [f2493 \in 0..2 |-> b2][2] IN l1622(3, (LET l5923(a3, b3) == a3 IN l5923(x, x) + l5923(1, y))) + l1622(1, [f9733 \in 0..2 |-> x][1])), (LET z3722 == 0 IN z3722 + z3722))!O9(0) # 14]_<<x, y>>
====
