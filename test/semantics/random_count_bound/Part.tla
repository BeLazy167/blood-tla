---- MODULE Part ----
EXTENDS Integers, FiniteSets, Sequences
CONSTANTS c, cs
VARIABLES v, g
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
PI == (([i1 \in 0..2 |-> v][3 % 3] + Cardinality(0..2)) % 4)
PB == (LET Pr4(a5) == TRUE IN (cs = {}))
PO(a) == ((LET n6 == (LET n7 == 3 IN v) IN (IF v = 2 THEN 0 ELSE 0))) % 4
PA == v' = (v + c) % 4
PU == PI + 1
PE == ENABLED PA
PQ(a) == a = v
====
