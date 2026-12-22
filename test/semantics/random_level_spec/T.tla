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
Lq(a) == LET cc == 0 Q == INSTANCE Part WITH v <- y, g <- f, cs <- 0..1, c <- cc IN Q!PI + Q!PO(a)
Lb(a) == LET cc == 0 Q == INSTANCE Part WITH v <- y, g <- f, cs <- 0..1, c <- cc IN Q!PB /\ Q!PQ(a)
F1(a2) == (a2) % 4
H3[i4 \in 0..2] == [f EXCEPT ![1] = @ + 1][[f EXCEPT ![0] = @ + 1][F1(y) % 3] % 3]
D6 == Ap(LAMBDA a7 : (f[1 % 3]) % 4, [f EXCEPT ![1] = @ + 1][Lq(y) % 3])
Act8(p9) == LET n12 == Cardinality({0, 1}) IN (((IF y \in {0, 1} THEN Lb(y) ELSE TRUE) /\ (0..2 \subseteq s))) /\ (f' = [f EXCEPT ![y % 3] = Ap(LAMBDA a10 : (F1(D6)) % 4, 3)]) /\ (UNCHANGED s) /\ (y' = (F1(D6)) % 4) /\ (\E zx \in {3 : e11 \in s} : x' = zx) /\ n12 >= 0
Act13(p14) == (((LET Op15(a16) == (p14) % 4 IN y) \in UNION {s, s})) /\ (y' \in {1, F1(y)}) /\ (Lb(y)) /\ (s' = s) /\ (\E zx \in 0..2 : x' = zx) /\ (UNCHANGED f)
Act19(p20) == (ENABLED (LET n22 == F1(y) IN (Set(y', (Lq(y)) % 4)) /\ n22 >= 0)) /\ (f' = f) /\ (Do(=, y', (Cardinality({0, 1})) % 4)) /\ ((LET Pr25(a26) == Lb(x) IN Pr25(D6))) /\ (x' = (f[x % 3]) % 4) /\ (s' = s) /\ (~((y' \in s' \/ p20 # 2)))
Init == x \in {0, 2} /\ y = 1 /\ f = [i \in 0..2 |-> i] /\ s \in {{}, {1}} /\ (Lb(D6) \/ x = 0)
Next == (\E r \in 0..2 : Act8(r)) \/ (\E r \in {0, 2} : Act13(r)) \/ (\E r \in 0..1 : Act19(r))
Inv == TRUE \/ x # 3
Ty == x \in 0..3 /\ y \in 0..3
Spec == Init /\ [][Next]_<<x, y, f, s>>
AC == ({x', 3} = (CHOOSE w28 \in SUBSET {0, 1} : y \in {0, 1} \/ w28 = {0, 1})) \/ x' # 2
====
