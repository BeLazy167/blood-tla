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
J(k) == INSTANCE Part WITH v <- x, g <- f, cs <- 0..0, c <- k
F1(a2) == (x) % 4
P3(a4) == ((CHOOSE w8 \in SUBSET {0, 1} : F1(a4) > F1(y) \/ w8 = {0, 1}) \in SUBSET {J(2)!PU})
Act10 == (UNCHANGED s) /\ (~(J(1)!PI # J(2)!PO(J(1)!PI))) /\ (y' = y) /\ (f' = [f EXCEPT ![<<J(2)!PO(y), J(2)!PO(J(1)!PI)>>[2] % 3] = [i13 \in 0..2 |-> y][F1(J(1)!PI) % 3]]) /\ (UNCHANGED x)
Act16(p17) == ((Assert(J(1)!PI # 3, 1) /\ (<<J(1)!PI, J(2)!PO(p17)>> \in {0, 1} \X 0..2))) /\ (y' = (x) % 4) /\ (x' \in {J(2)!PO(J(2)!PU), F1(p17)}) /\ ((J(2)!PO(p17) \in {0, 1})) /\ (UNCHANGED f) /\ (s' \in {{0, 1}, 0..2}) /\ (P3(x))
Act20 == (UNCHANGED x) /\ ((\E q24 \in {} : TRUE)) /\ (f' = [i \in 0..2 |-> ((CHOOSE m27 \in 0..2 : 3 # J(2)!PO(J(1)!PI))) % 4]) /\ (UNCHANGED s) /\ (y' = y)
Init == x \in {0, 2} /\ y = 0 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}}
Next == Act10 \/ (\E r \in 0..1 : Act16(r)) \/ Act20
Inv == (((LET t34 == {} IN 0..2) \in SUBSET {m35 \in {} : <<1>>[m35] = 1}) <=> (LET Pr41(a42) == (2 # a42 <=> TRUE) IN ENABLED J(1)!PA)) \/ TRUE
Ty == x \in 0..3 /\ y \in 0..3
Spec == Init /\ [][Next]_<<x, y, f, s>>
AC == ENABLED J(1)!PA \/ x' # 2
Al == [x |-> x, n |-> (IF (IF 2 \in {J(2)!PU} THEN TRUE ELSE J(2)!PU \in {J(2)!PU}) THEN (CHOOSE c43 \in 0..3 : 1 > J(2)!PO(c43) \/ c43 = 3) ELSE (LET n44 == J(1)!PI IN 2)), e |-> (J(2)!PQ(x) /\ TRUE)]
====
