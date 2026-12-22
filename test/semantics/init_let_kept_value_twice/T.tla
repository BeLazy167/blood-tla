---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Bw(p) == x = p /\ y = p
Br(p) == p = p /\ y = p /\ p > 0
Bc(p) == x \in {1, 2, 3} /\ p > 2 /\ y = p
Bd(p) == x \in {1, 2} /\ p > 0 /\ y \in {p, p + 5} /\ y > p - 1
Ff(f) == y = f[1] /\ f[2] = x + 2
RECURSIVE Rr(_)
Rr(k) == IF k = 0 THEN x ELSE LET q == Rr(k - 1) IN q + q
Init == x \in {1, 2} /\ y = LET a == IF PrintT(<<x>>) THEN x ELSE 2 IN a + a
Next == UNCHANGED <<x, y>>
Inv == PrintT(<<x, y>>)
====
