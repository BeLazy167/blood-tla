---- MODULE Part ----
EXTENDS Integers, FiniteSets, Sequences
CONSTANTS c, cs
VARIABLES v, g
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
PI == 2
PB == (IF (c < c) THEN TRUE ELSE ~(3 \in {0, 1}))
PO(a) == (a) % 4
PA == v' = (v + c) % 4
PU == PI + 1
PE == ENABLED PA
PQ(a) == a = v
====
