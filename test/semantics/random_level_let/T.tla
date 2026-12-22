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
Lq(a) == LET Q == INSTANCE Part WITH v <- y, g <- f, cs <- 0..1, c <- a IN Q!PI + Q!PO(a)
Lb(a) == LET Q == INSTANCE Part WITH v <- y, g <- f, cs <- 0..1, c <- 1 IN Q!PB /\ Q!PQ(a)
H1[i2 \in 0..2] == (IF (IF Lq(y) \in {i2} THEN i2 \in {i2} ELSE Lq(x) < 3) THEN Lq(x) ELSE 3)
F3(a4) == ([f EXCEPT ![2] = Ap(LAMBDA a5 : (Lq(a4)) % 4, Lq(a4))][Lq(3) % 3]) % 4
P6(a7) == ENABLED (LET n10 == Lq(x) IN ((IF x < F3(a7) THEN 2 \in s ELSE 1 = x)) /\ (s' = s) /\ (f' = f) /\ ((LET Pr8(a9) == Lq(y) \in 0..2 IN TRUE)) /\ (y' \in {F3(a7), Lq(y)}) /\ (x' = (2) % 4) /\ n10 >= 0)
Act11(p12) == (((IF 2 \in {p12} THEN 1 < 2 ELSE TRUE) /\ (TRUE => TRUE))) /\ (s' = {Lq(p12), 1}) /\ (\E zx \in 0..2 : x' = zx) /\ ((\E q14 \in {p12} : 3 \in {})) /\ (y' \in {F3(x), 0}) /\ ((~(Lb(y)) \/ (0 \in s <=> x \in {0, 1}))) /\ (UNCHANGED f)
Act17 == LET n22 == Lq(3) IN ((IF TRUE THEN (IF Lb(y) THEN TRUE ELSE Lb(y)) ELSE (Lb(x) => TRUE))) /\ (UNCHANGED f) /\ (y' \in {x, x}) /\ (x' = ([i20 \in 0..2 |-> 1][F3(x) % 3]) % 4) /\ ((LET n21 == 1 IN TRUE)) /\ (s' = 0..2) /\ ((ENABLED (((2 # F3(x) /\ y \in {})) /\ (UNCHANGED s) /\ (UNCHANGED f)))') /\ n22 >= 0
Act23 == (TRUE) /\ (UNCHANGED y) /\ (UNCHANGED s) /\ (f' = [i \in 0..2 |-> ([i25 \in 0..2 |-> 2][y % 3]) % 4]) /\ (x' \in {2, F3(y)})
Init == x \in {0, 0} /\ y = 2 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}}
Next == (\E r \in 0..1 : Act11(r)) \/ Act17 \/ Act23
Inv == P6(y) \/ x + y < 5
Ty == x \in 0..3 /\ y \in 0..3
====
