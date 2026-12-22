---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y, f, s
Set(a, b) == a = b
Do(O(_, _), a, b) == O(a, b)
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
Rn == 2
Rf(a) == (a + 1) % 4
RS == {0, 1, 2}
RECURSIVE RecF(_)
RecF(n) == IF n = 0 THEN x ELSE RecF(n - 1) + y
RecP(n) == \A i \in 0..n : f[i % 3] >= 0
J == INSTANCE Part WITH v <- x, g <- f, cs <- 0..0, c <- 0
F1(a2) == (Ap(J!PO, f[J!PO(J!PU)])) % 4
Act4(p5) == LET n18 == 3 IN ((LET n6 == [i7 \in 0..2 |-> 0][J!PU % 3] IN ENABLED (LET n10 == Cardinality(s) IN (y \in {}) /\ (s' = s) /\ (UNCHANGED f) /\ (x' = (2) % 4) /\ (UNCHANGED y) /\ n10 >= 0))) /\ (x' = (p5) % 4) /\ (f' = [f EXCEPT ![3 % 3] = (F1(y))]) /\ (y' \in {J!PO(J!PI), p5}) /\ (UNCHANGED s) /\ (~(Th(LAMBDA a17 : J!PQ(J!PI), F1(J!PI)))) /\ n18 >= 0
Act19 == (1 \in s) /\ (UNCHANGED f) /\ ((F1(J!PI) \in {})) /\ (\E zy \in UNION {{x}, {0, 1}} : y' = zy) /\ (\E zx \in {x} : x' = zx) /\ (s' \in {{J!PU}, {0, 1}}) /\ ((~(F1(y) \in s) /\ ENABLED ((TRUE) /\ (y' = (F1(J!PI)) % 4))))
Init == x \in {0, 0} /\ y = 1 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}} /\ ((TRUE => (\A q23 \in 0..2 : J!PQ(J!PI))) \/ x = 0)
Next == (\E r \in 0..1 : Act4(r)) \/ Act19
Inv == (ENABLED (LET n24 == [q |-> y].q IN (J!PQ(x)) /\ (\E zx \in UNION {{0, 1}, {J!PI}} : x' = zx) /\ ((TRUE /\ 2 \in {J!PI})) /\ (UNCHANGED f) /\ (s' = s) /\ n24 >= 0) <=> ENABLED (LET n26 == (CHOOSE c27 \in 0..3 : 0 \in {0, 1} \/ c27 = 3) IN (J!PI \in {}) /\ (s' = s) /\ ((J!PO(J!PI) \in {0, 1})) /\ (UNCHANGED y) /\ n26 >= 0)) \/ TRUE
Ty == x \in 0..3 /\ y \in 0..3
C == ([i28 \in 0..2 |-> F1(J!PI)][J!PO(J!PU) % 3] < [f EXCEPT ![0] = 3][J!PO(J!PI) % 3]) \/ y < 2
AC == ((J!PO(J!PI) \in 0..2))' \/ x' # 2
====
