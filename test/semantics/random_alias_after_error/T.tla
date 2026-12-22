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
H1[i2 \in 0..2] == y
P3(a4) == ([i5 \in 0..2 |-> 0][y % 3] < (CHOOSE c6 \in 0..3 : 3 = 3 \/ c6 = 3))
Act7 == LET n12 == (LET Op13(a14) == (3) % 4 IN Op13(y)) IN ((2 \in {x, x})) /\ (Set(y', ((3)) % 4)) /\ (s' \in {{}, s}) /\ (UNCHANGED f) /\ ((x # 3)) /\ (x' = x) /\ ((x' # x' \/ (0 >= x))) /\ n12 >= 0
Act15(p16) == (UNCHANGED x) /\ (Th(LAMBDA a18 : TRUE, p16)) /\ (s' = UNION {{x}, 3}) /\ (f' = [i \in 0..2 |-> ((CHOOSE c22 \in 0..3 : TRUE \/ c22 = 3)) % 4]) /\ (y' = y) /\ (((TRUE)' \/ (<<x, 0>> \in {0, 1} \X s))) /\ ((ENABLED (((LET n25 == x IN TRUE)) /\ (Set(x', (3) % 4)) /\ ((1 < p16 <=> P3(p16))) /\ (f' = [f EXCEPT ![y % 3] = 0]) /\ (s' \in {0..2, {}}) /\ (Do(=, y', (2) % 4))))')
Act27 == LET n32 == (2) IN ((Ap(LAMBDA a28 : (3) % 4, 0) >= Ap(LAMBDA a29 : (0) % 4, y))) /\ (f' = f) /\ (y' \in {3, y}) /\ (x' \in {2, 2}) /\ (s' \in {{y}, s}) /\ n32 >= 0
Init == x \in {0, 2} /\ y = 1 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}}
Next == Act7 \/ (\E r \in 0..1 : Act15(r)) \/ Act27
Inv == Th(LAMBDA a33 : 0 > 2, (<<y, 1>>[2] + Cardinality({0, 1})) % 4) \/ x + y < 5
Ty == x \in 0..3 /\ y \in 0..3
V == <<x, y, s>>
Al == [x |-> x, n |-> ([f EXCEPT ![2] = @ + 1][x % 3]), e |-> (2 # x)]
====
