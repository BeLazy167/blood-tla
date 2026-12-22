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
J == INSTANCE Part WITH v <- y, g <- f, cs <- 0..1, c <- 2
F1(a2) == (J!PI) % 4
Dd == INSTANCE Deep WITH z <- x
Act3 == (y' \in {J!PO(J!PI), J!PU}) /\ (~(0 <= Dd!N!Lv)) /\ (Set(x', ((F1(Dd!M(x)!Lv))) % 4)) /\ (s' \in {s, {0, 1}}) /\ ((Dd!N!Lo(y) \in 0..2)) /\ (UNCHANGED f)
Act8 == (UNCHANGED x) /\ (y' \in {Dd!N!Lo(x), 1}) /\ (f' = f) /\ (UNCHANGED s)
Init == x \in {0, 1} /\ y = 1 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}}
Next == Act3 \/ Act8
Inv == ENABLED Dd!N!Ls
Ty == x \in 0..3 /\ y \in 0..3
AC == (LET n15 == [i16 \in 0..2 |-> x'][J!PO(Dd!N!Lv) % 3] IN ENABLED ((x' \in {J!PO(J!PI), y}) /\ (y' \in {Dd!N!Lo(n15), F1(y)}) /\ (Th(LAMBDA a17 : TRUE, 3)) /\ (s' \in {0..2, {y}}))) \/ x' # 2
====
