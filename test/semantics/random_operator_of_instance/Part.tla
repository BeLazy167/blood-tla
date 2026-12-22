---- MODULE Part ----
EXTENDS Integers, FiniteSets, Sequences
CONSTANTS c, cs
VARIABLES v, g
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
PI == (LET Op1(a2) == ([i3 \in 0..2 |-> 1][c % 3]) % 4 IN (CHOOSE c4 \in 0..3 : v # v \/ c4 = 3))
PB == (<<2, 2>>[1] # [i5 \in 0..2 |-> 3][2 % 3])
PO(a) == ((LET n6 == Cardinality({}) IN (IF a \in 0..2 THEN 2 ELSE n6))) % 4
PA == v' = (v + c) % 4
PU == PI + 1
PE == ENABLED PA
PQ(a) == a = v
====
