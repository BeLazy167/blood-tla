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
J(k) == INSTANCE Part WITH v <- x, g <- f, cs <- 0..0, c <- k
H1[i2 \in 0..2] == (LET n3 == (LET Op4(a5) == (3) % 4 IN 1) IN (3 + J(0)!PO(n3)) % 4)
F6(a7) == ((IF ENABLED J(0)!PA THEN Cardinality({a7}) ELSE (1 + 2) % 4)) % 4
F8(a9) == ((LET Op10(a11) == ((F6(a11))) % 4 IN Ap(LAMBDA a12 : (y) % 4, x))) % 4
Act13(p14) == (UNCHANGED s) /\ (J(2)!PU = 2) /\ (Set(x', ([i17 \in 0..2 |-> 0][J(1)!PI % 3]) % 4)) /\ (y' = ([i18 \in 0..2 |-> J(0)!PO(x)][F8(J(1)!PI) % 3]) % 4) /\ (f' = [f EXCEPT ![Ap(LAMBDA a19 : (F8(a19)) % 4, 1) % 3] = Ap(LAMBDA a20 : (J(0)!PO(p14)) % 4, J(0)!PO(J(1)!PI))]) /\ (ENABLED J(0)!PA)
Act21(p22) == (2 \in {0, 1}) /\ (s' \in {0..2, {J(1)!PI}}) /\ (\E zx \in {1 : e24 \in s} : x' = zx) /\ (UNCHANGED f) /\ (y' = y)
Init == x \in {0, 1} /\ y = 2 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}} /\ ((LET Pr30(a31) == (J(2)!PU \in s /\ J(1)!PI \in {}) IN (Pr30(y) \/ 2 \in 0..2)) \/ x = 0)
Next == (\E r \in {y} : Act13(r)) \/ (\E r \in 0..1 : Act21(r))
Inv == TRUE \/ x + y < 5
Ty == x \in 0..3 /\ y \in 0..3
V == <<x, Ap(J(0)!PO, (CHOOSE c32 \in 0..3 : TRUE \/ c32 = 3))>>
====
