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
J(k) == INSTANCE Part WITH v <- x, g <- f, cs <- 0..2, c <- k
F1(a2) == ((CHOOSE c3 \in 0..3 : (y \in {y}) \/ c3 = 3)) % 4
H4[i5 \in 0..2] == (CASE (J(0)!PI < F1(J(1)!PU)) -> F1(J(0)!PO(x)) [] (LET n10 == F1(J(0)!PO(x)) IN J(1)!PU \in {0, 1}) -> 2)
P15(a16) == (Ap(LAMBDA a17 : (F1(J(0)!PO(x))) % 4, a16) < [f EXCEPT ![1] = @ + 1][J(0)!PO(x) % 3])
Dd == INSTANCE Deep WITH z <- x
Act18 == LET n26 == (1) IN (1 \in {J(1)!PU}) /\ (y' = (x) % 4) /\ (f' = f) /\ (Set(x', (F1(Dd!Dv)) % 4)) /\ (s' = (LET t21 == 0..2 IN {})) /\ (Th(LAMBDA a22 : (LET Pr23(a24) == 2 \in {Dd!Dv} IN P15(J(1)!PU)), F1(y'))) /\ ((ENABLED (LET n25 == (IF F1(J(0)!PI) \in {J(0)!PO(x)} THEN x ELSE Dd!N!Lv) IN (UNCHANGED f) /\ n25 >= 0))') /\ n26 >= 0
Act27 == (Dd!M(1)!Lv <= 0) /\ (f' = f) /\ (Set(x', ([f EXCEPT ![0] = @ + 1][J(0)!PI % 3]) % 4)) /\ (UNCHANGED y) /\ (s' = s) /\ (((LET n29 == y' IN P15(Dd!M(1)!Lv)) \/ P15(J(1)!PU))) /\ (ENABLED (((LET n30 == F1(x) IN TRUE)) /\ (UNCHANGED f)))
Act31(p32) == (((Dd!M(1)!Lv = 3 /\ TRUE) => ENABLED Dd!N!Ls)) /\ (UNCHANGED s) /\ ((0 \in {})) /\ (\E zx \in ({0, 1} \cup {0, 1}) : x' = zx) /\ (y' = y) /\ (f' = [f EXCEPT ![(F1(y)) % 3] = p32])
Init == x \in {0, 0} /\ y = 1 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}} /\ ((Ap(Dd!N!Lo, F1(J(0)!PI)) # (LET Op38(a39) == (0) % 4 IN F1(J(0)!PO(x)))) \/ x = 0)
Next == Act18 \/ Act27 \/ (\E r \in 0..1 : Act31(r))
Inv == (\A q40 \in (Nat \cap {m42 \in Nat : Dd!N!Lo(Dd!Dv) # m42}) : (<<Dd!N!Lo(x), x>> \in ({0, 1} \ {}) \X (CHOOSE w49 \in SUBSET {0, 1} : TRUE \/ w49 = {0, 1}))) \/ x + y < 5
Ty == x \in 0..3 /\ y \in 0..3
Spec == Init /\ [][Next]_<<x, y, f, s>>
V == <<x, y, s>>
AC == ENABLED J(1)!PA \/ x' # 2
====
