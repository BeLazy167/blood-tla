---- MODULE Part ----
EXTENDS Integers, FiniteSets, Sequences
CONSTANTS c, cs
VARIABLES v, g
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
PI == (c)
PB == (v \in {v, c})
PO(a) == (v) % 4
PA == v' = (v + c) % 4
PU == PI + 1
PE == ENABLED PA
PQ(a) == a = v
====
